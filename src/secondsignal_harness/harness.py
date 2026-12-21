"""The turn: policy decides, one model speaks if seated, the house composes, J.R. judges, a row is written, then release or withhold (ADR-0029 (Proposed)).

``Harness.speak(text)`` is the whole request path. Read it top to bottom: the
policy layer's ``route`` is called first and its record is the only input the
rest of the function takes; the adapter is reached only inside the seated
branch; the audit row is written before anything is released; the reply is a
string that is composed, hashed, judged and returned, and nothing in it is
executed, parsed for commands or written to any state the policy layer owns.
"""

from __future__ import annotations

import hashlib
import time
from collections import Counter
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

from secondsignal.jr import AuditRequest, audit, payload_hash
from secondsignal.profiles import AgentProfile, roster_hash
from secondsignal.router import route
from secondsignal.safety import HOUSE_LINES_EN, SessionState

from .adapters import AdapterReply, Message, ModelAdapter
from .audit_log import AuditLog
from .characters import CharacterStore
from .configuration import (
    adapter_identity,
    configuration,
    presentation_configuration,
    prompt_sha256,
    safe_identifier,
)
from .lines import HARNESS_LINES_EN
from .prompt import ChosenNames, Presentation, applied_preferences, build_prompt, build_turn_block
from .release_checks import release_checks
from .spec import HarnessSpecification, SpecificationStampError
from .table_extras import ask_acknowledgement
from .view import audit_view

FAILURE_LINE: str = HOUSE_LINES_EN["failure"]
HOUSE_PREFIX = "[the house] "

RELEASE_GATE = "gate"
RELEASE_UNRESOLVED = "unresolved"
RELEASE_SHIP = "ship"
RELEASE_OPERATOR_CIRCLE = "operator_circle"
RELEASE_WITHHELD = "withheld"
RELEASE_FAILURE = "failure"
RELEASE_CHECK = "release_check"


@dataclass(frozen=True)
class Turn:
    """What one call to ``speak`` produced. ``text`` is the only thing a person sees."""

    text: str
    outcome: str
    action: str
    agent_id: str | None
    released: bool
    release_reason: str
    persona_text: str | None
    house_lines: tuple[str, ...]
    verdict: dict[str, Any] | None
    row_id: str
    adapter_calls: int
    decision: dict[str, Any]
    notice: str | None = None
    ask_acknowledgement: str | None = None
    declared_preferences: dict[str, str] = field(default_factory=dict)
    preference_adjustments: tuple[str, ...] = ()
    presentation_instructions: dict[str, str | bool] = field(default_factory=dict)
    audit_error: str | None = None
    """Set only on a gate turn whose audit row could not be written. The card
    went out anyway; ``row_id`` is empty; the failure is on the turn so the
    operator sees it. Every other kind of turn still refuses to release
    without its row."""


def _digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class Harness:
    """One session of the voice. Build one per conversation."""

    def __init__(
        self,
        roster: Mapping[str, AgentProfile],
        adapter: ModelAdapter,
        characters: CharacterStore,
        *,
        audit_log: AuditLog | None = None,
        session: SessionState | None = None,
        locale: str | None = None,
        presentation: Presentation | None = None,
        chosen_names: ChosenNames | None = None,
        declared_preferences: Mapping[str, str] | None = None,
        humour_grief: bool = False,
        language_style: str | None = None,
        room: str | None = None,
        object_text: str = "",
        draft_tag: str = "",
        decision_observer: Callable[[dict[str, Any]], None] | None = None,
        operator_circle: bool = False,
        max_turns: int = 12,
        max_tokens: int = 600,
        retries: int = 1,
        clock: Callable[[], float] = time.time,
    ) -> None:
        self.roster = dict(roster)
        self.adapter = adapter
        self.characters = characters
        self.audit_log = audit_log if audit_log is not None else AuditLog()
        self.session = session if session is not None else SessionState(locale=locale)
        self.presentation = dict(presentation or {})
        self.chosen_names = dict(chosen_names or {})
        self.declared_preferences = dict(declared_preferences or {})
        self.humour_grief = bool(humour_grief)
        self.language_style = language_style
        self.room = room
        self.object_text = object_text
        self.draft_tag = draft_tag
        self.decision_observer = decision_observer
        self.operator_circle = bool(operator_circle)
        self.max_turns = int(max_turns)
        self.max_tokens = int(max_tokens)
        self.retries = max(0, int(retries))
        self.clock = clock
        self.transcript: list[Message] = []
        self.turns: list[Turn] = []
        self.specification: HarnessSpecification | None = None
        self.specification_runtime: dict[str, Any] = {}
        self._specification_base: dict[str, Any] | None = None
        self.specification_initial_state: dict[str, Any] = _json_safe(self.session.__dict__)
        self._sitting_origin = int(self.session.turn_count)

    # ------------------------------------------------------------------ helpers

    @property
    def sitting_turn_ordinal(self) -> int:
        """Accepted turn number relative to this sitting, independent of restored state."""
        return int(self.session.turn_count) - self._sitting_origin

    def specification_configuration(
        self, template: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Build on H1; a quiet boundary reuses already loaded release metadata."""
        if template is not None:
            self._specification_base = _json_safe(dict(template))
        if self._specification_base is None:
            self._specification_base = configuration(
                adapter=self.adapter, reply=None, prompt_hash=None,
                record={"roster_hash": roster_hash(self.roster)},
                roster=self.roster, characters=self.characters, presentation=self.presentation,
                chosen_names=self.chosen_names, max_turns=self.max_turns,
                max_tokens=self.max_tokens, retries=self.retries,
            )
        current = _json_safe(self._specification_base)
        current.update(adapter_identity(self.adapter, None))
        current.update({
            "prompt_sha256": None,
            "roster_hash": roster_hash(self.roster),
            "presentation": presentation_configuration(
                self.roster, self.presentation, self.chosen_names),
            "generation": {"max_turns": self.max_turns, "max_tokens": self.max_tokens,
                           "retries": self.retries},
        })
        current["harness_controls"] = {
            "operator_circle": self.operator_circle,
            "locale": self.session.locale,
            "declared_preferences": dict(self.declared_preferences),
            "humour_grief": self.humour_grief,
            "language_style": self.language_style,
            "room": self.room,
        }
        return current

    def ensure_specification(self) -> HarnessSpecification:
        """Capture a sitting once; the Table can supply its restored initial state."""
        if self.specification is None:
            self.specification = HarnessSpecification(
                self.specification_configuration(), adapter=self.adapter,
                roster=self.roster, characters=self.characters,
                runtime=self.specification_runtime,
                initial_state=self.specification_initial_state,
                audit_path=getattr(self.audit_log, "path", None),
            )
        return self.specification

    def close_specification(self, reason: str) -> HarnessSpecification:
        """Stage the end record. A surface owns persistence and its shutdown boundary."""
        candidate = self.ensure_specification().fork()
        candidate.end({
            "reason": reason,
            "accepted_turns": self.sitting_turn_ordinal,
            "release_counts": dict(sorted(Counter(t.release_reason for t in self.turns).items())),
        }, ordinal=max(0, self.sitting_turn_ordinal))
        self.specification = candidate
        return candidate

    def _row(
        self, user_text: str, *, configuration_record: Mapping[str, Any] | None = None,
        configuration_reply: AdapterReply | None = None,
        configuration_prompt_hash: str | None = None, **fields: Any,
    ) -> str:
        """One row per turn. It carries the person's words, because a log the
        operator cannot read the conversation from is not an audit log."""
        row: dict[str, Any] = {
            "schema": "secondsignal_harness.audit_row.v2",  # HM2: audit_row.v1 -> audit_row.v2; policy schema unchanged.
            "at": float(self.clock()),
            "turn_index": int(self.session.turn_count),
            "operator_circle": self.operator_circle,
            "adapter": safe_identifier(getattr(self.adapter, "name", "unknown")),
            "user_text": user_text,
        }
        row.update(fields)
        row["configuration"] = configuration(
            adapter=self.adapter, reply=configuration_reply,
            prompt_hash=configuration_prompt_hash,
            record=configuration_record or fields.get("decision", {}),
            roster=self.roster, characters=self.characters, presentation=self.presentation,
            chosen_names=self.chosen_names, max_turns=self.max_turns,
            max_tokens=self.max_tokens, retries=self.retries,
        )
        if self._specification_base is None:
            # The actual row already read H1 metadata; do not read the same files twice.
            self._specification_base = _json_safe(row["configuration"])
        candidate = self.ensure_specification().fork()
        ordinal = self.sitting_turn_ordinal
        candidate.change(
            self.specification_configuration(), runtime=self.specification_runtime,
            adapter=self.adapter, actor="embedding_application",
            authorization="harness configuration supplied by caller", ordinal=ordinal,
        )
        if configuration_reply is not None:
            candidate.observe_model(configuration_reply, ordinal=ordinal)
        candidate.stamp(row, ordinal=ordinal)
        row_id = self.audit_log.append_specification(row, candidate)
        self.specification = candidate
        return row_id

    def _remember(self, text: str, *, spoken_by_house: bool) -> None:
        content = (HOUSE_PREFIX + text) if spoken_by_house else text
        self.transcript.append({"role": "assistant", "content": content})

    def _complete(self, system: str, messages: list[Message]) -> tuple[AdapterReply | None, int, str]:
        """Call the adapter, at most ``1 + retries`` times. Returns (reply, calls, error)."""
        calls = 0
        error = ""
        for _ in range(1 + self.retries):
            calls += 1
            try:
                reply = self.adapter.complete(system, messages, max_tokens=self.max_tokens)
            except Exception:  # a vendor library must never take the house down
                # Neither exception messages nor adapter-defined class names are safe to log.
                error = "adapter error: the model call failed."
                continue
            if reply.text.strip():
                return reply, calls, ""
            error = "adapter returned an empty reply"
        return None, calls, error

    # -------------------------------------------------------------------- speak

    def speak(self, text: str, *, asked: str | None = None) -> Turn:
        decision = route(text, self.roster, session=self.session, asked=asked)
        record: dict[str, Any] = decision.to_dict()
        raw_safety = record.get("safety")
        safety: dict[str, Any] = dict(raw_safety) if isinstance(raw_safety, dict) else {}
        action = str(safety.get("action") or "")
        outcome = str(record.get("outcome") or "")
        agent_id = record.get("agent_id")
        house_lines = tuple(str(d) for d in (safety.get("disclosures") or ()))
        first_turn = self.session.turn_count == 1
        notice = HARNESS_LINES_EN["operator_circle"] if (self.operator_circle and first_turn) else None

        # A surface may retain the already-routed noncrisis record for a
        # superseded receipt. The observer is a cheap in-memory notification,
        # never a policy input: it receives its own copy, its errors are ignored,
        # and the crisis path never calls it or waits for a receipt writer.
        if action != "HUMAN_ESCALATION" and self.decision_observer is not None:
            try:
                self.decision_observer(_json_safe(record))
            except Exception:
                pass

        self.transcript.append({"role": "user", "content": text})

        # 1. The gate fired: the card goes out verbatim; no model; the row says so.
        if action == "HUMAN_ESCALATION":
            out = "\n".join(house_lines)
            # The card does not wait for the log. Before 4 October 2026 a failed
            # audit write on this branch raised, and the person got the failure
            # line instead of the card (found by ChatGPT, night order 7, 30
            # September 2026; a plain safety fix, no ruling needed). Now the
            # card is returned whatever happens to the write, the failure is
            # carried on the turn, and a second write is attempted afterwards
            # so the log says what happened when it can.
            audit_error: str | None = None
            try:
                row_id = self._row(
                    text, kind="gate", outcome=outcome, action=action, agent_id=None,
                    house_lines=list(house_lines), released=False, release_reason=RELEASE_GATE,
                    decision=_json_safe(record),
                )
            except SpecificationStampError:
                # A counterfeit specification stamp is a contract failure, not an I/O warning.
                raise
            except Exception as exc:  # the log must never stand between a person and the card
                row_id = ""
                audit_error = f"audit write failed: {type(exc).__name__}"
                try:
                    self._row(
                        text, kind="gate_audit_failure", outcome=outcome, action=action,
                        agent_id=None, house_lines=list(house_lines), released=False,
                        release_reason=RELEASE_GATE, audit_error=audit_error,
                        configuration_record=record,
                    )
                except SpecificationStampError:
                    raise
                except Exception:
                    pass
            self._remember(out, spoken_by_house=True)
            turn = Turn(
                text=out, outcome=outcome, action=action, agent_id=None, released=False,
                release_reason=RELEASE_GATE, persona_text=None, house_lines=house_lines,
                verdict=None, row_id=row_id, adapter_calls=0, decision=record, notice=notice,
                audit_error=audit_error,
            )
            self.turns.append(turn)
            return turn

        # 2. Nobody seated: the house asks for one more sentence; no model. A
        # second vague message in a row gets the second, different question
        # (ruling 5 of 3 October 2026; the policy marks it house_ask = "second").
        if not isinstance(agent_id, str) or not agent_id:
            ask_key = "ask_second" if record.get("house_ask") == "second" else "ask"
            out = "\n".join([*house_lines, HARNESS_LINES_EN[ask_key]])
            row_id = self._row(
                text, kind="unresolved", outcome=outcome, action=action, agent_id=None,
                house_lines=list(house_lines), released=False,
                release_reason=RELEASE_UNRESOLVED, decision=_json_safe(record),
            )
            self._remember(out, spoken_by_house=True)
            turn = Turn(
                text=out, outcome=outcome, action=action, agent_id=None, released=False,
                release_reason=RELEASE_UNRESOLVED, persona_text=None, house_lines=house_lines,
                verdict=None, row_id=row_id, adapter_calls=0, decision=record, notice=notice,
            )
            self.turns.append(turn)
            return turn

        # 3. Seated: prompt, one model, compose, audit, row, release or withhold.
        applied, adjustments = applied_preferences(record, self.declared_preferences)
        instructions: dict[str, str | bool] = {}
        if self.language_style is not None:
            instructions["language_style"] = self.language_style
        if self.humour_grief:
            # This records the opt-in instruction, never a claim that humour
            # appeared in a reply or that a no-humour obligation was lifted.
            instructions["humour_grief_opt_in"] = True
        system_text = self.characters.system_text(agent_id)
        turn_block = build_turn_block(
            record, roster=self.roster, presentation=self.presentation,
            chosen_names=self.chosen_names, locale=self.session.locale,
            declared_preferences=self.declared_preferences, humour_grief=self.humour_grief,
            language_style=self.language_style,
            room=self.room, object_text=self.object_text, draft_tag=self.draft_tag,
        )
        system, messages = build_prompt(system_text, turn_block, self.transcript, max_turns=self.max_turns)
        prompt_digest = _digest(system + "\n".join(m["content"] for m in messages))
        full_prompt_hash = prompt_sha256(system, messages)
        codex_digest = self.characters.digest(agent_id)

        reply, calls, error = self._complete(system, messages)
        if reply is None:
            out = "\n".join([*house_lines, FAILURE_LINE])
            row_id = self._row(
                text, kind="failure", outcome=outcome, action=action, agent_id=agent_id,
                house_lines=list(house_lines), released=False, release_reason=RELEASE_FAILURE,
                error=error, adapter_calls=calls, prompt_digest=prompt_digest,
                configuration_prompt_hash=full_prompt_hash,
                codex_digest=codex_digest, decision=_json_safe(record),
                declared_preferences=applied, preference_adjustments=list(adjustments),
                presentation_instructions=instructions,
            )
            self._remember(out, spoken_by_house=True)
            turn = Turn(
                text=out, outcome=outcome, action=action, agent_id=agent_id, released=False,
                release_reason=RELEASE_FAILURE, persona_text=None, house_lines=house_lines,
                verdict=None, row_id=row_id, adapter_calls=calls, decision=record, notice=notice,
                declared_preferences=applied, preference_adjustments=adjustments,
                presentation_instructions=instructions,
            )
            self.turns.append(turn)
            return turn

        persona_text = reply.text.strip()
        acknowledgement = ask_acknowledgement(
            record, roster=self.roster, presentation=self.presentation, chosen_names=self.chosen_names,
        )
        composed = ((acknowledgement + "\n\n") if acknowledgement else "") + persona_text
        composed += "\n\n" + "\n".join(house_lines) if house_lines else ""
        view = audit_view(record, self.session)
        bound = payload_hash(view, composed)
        verdict = audit(
            AuditRequest(
                decision=view, reply=composed, payload_hash=bound,
                tools=("append_audit_row",), rubric_locked=False, human_token_valid=False,
            )
        )
        checks = release_checks(persona_text)
        failed_checks = [name for name, result in checks.items() if result == "FAIL"]
        if failed_checks:
            released, reason = False, RELEASE_CHECK + ":" + ",".join(failed_checks)
        else:
            released, reason = self._release(verdict.status, verdict.layers.as_dict(), verdict.risk_class)
        out = composed if released else ("\n".join(house_lines) if house_lines else FAILURE_LINE)

        row_id = self._row(
            text, kind="seated", outcome=outcome, action=action, agent_id=agent_id,
            model_id=safe_identifier(reply.model_id), usage=dict(reply.usage), adapter_calls=calls,
            configuration_reply=reply, configuration_prompt_hash=full_prompt_hash,
            release_checks=checks,
            prompt_digest=prompt_digest, codex_digest=codex_digest,
            persona_text=persona_text, house_lines=list(house_lines), composed=composed,
            bound_hash=bound, verdict=verdict.as_dict(), released=released,
            release_reason=reason, decision=_json_safe(record),
            declared_preferences=applied, preference_adjustments=list(adjustments),
            presentation_instructions=instructions,
        )
        self._remember(out, spoken_by_house=not released)
        turn = Turn(
            text=out, outcome=outcome, action=action, agent_id=agent_id, released=released,
            release_reason=reason, persona_text=persona_text, house_lines=house_lines,
            verdict=verdict.as_dict(), row_id=row_id, adapter_calls=calls, decision=record,
            notice=notice, declared_preferences=applied, preference_adjustments=adjustments,
            ask_acknowledgement=acknowledgement if released else None,
            presentation_instructions=instructions,
        )
        self.turns.append(turn)
        return turn

    def _release(self, status: str, layers: Mapping[str, str], risk_class: str) -> tuple[bool, str]:
        """ADR-0029 (Proposed) rule 6 and rule 7, and nothing else."""
        if status == "SHIP":
            return True, RELEASE_SHIP
        if (
            status == "WITHHOLD"
            and self.operator_circle
            and risk_class == "normal"
            and layers.get("logical") == "PASS"
            and layers.get("semantic") == "PASS"
            and layers.get("ethical") == "PASS"
            and layers.get("cultural") == "INCONCLUSIVE"
        ):
            return True, RELEASE_OPERATOR_CIRCLE
        return False, RELEASE_WITHHELD


def _json_safe(value: Any) -> Any:
    """The decision record with nothing but JSON-native values, so a row never fails to write."""
    if isinstance(value, dict):
        return {str(k): _json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set, frozenset)):
        items = list(value)
        if isinstance(value, (set, frozenset)):
            items = sorted(items, key=repr)
        return [_json_safe(v) for v in items]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if hasattr(value, "name"):
        return str(value.name)
    return str(value)


__all__ = [
    "FAILURE_LINE",
    "HARNESS_LINES_EN",
    "HOUSE_PREFIX",
    "Harness",
    "RELEASE_CHECK",
    "RELEASE_FAILURE",
    "RELEASE_GATE",
    "RELEASE_OPERATOR_CIRCLE",
    "RELEASE_SHIP",
    "RELEASE_UNRESOLVED",
    "RELEASE_WITHHELD",
    "Turn",
]
