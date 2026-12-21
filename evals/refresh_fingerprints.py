"""Show, and with --write move, the pinned fingerprints in tests/fingerprints.json.

    python evals/refresh_fingerprints.py
        prints every pin, old and new side by side; exits 1 if any moved
    python evals/refresh_fingerprints.py --write --reason "why they moved"
        moves every pin that differs and adds the date, old -> new and the reason to its history
"""
from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tests"), str(ROOT), str(ROOT / "src")]

import fingerprints  # noqa: E402


def current() -> dict[str, dict]:
    """Every fingerprint as the tree computes it now."""
    values: dict[str, dict] = {}
    for name, package in fingerprints.PACKAGES.items():
        count, digest = fingerprints.package_digest(package)
        values[name] = {"files": count, "sha256": digest}
    import test_p1_declared_ask as p1

    from secondsignal import load_roster
    for name, digest in p1.p1_fingerprints(load_roster()).items():
        values[name] = {"sha256": digest}
    return values


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--reason", default="")
    parser.add_argument("--date", default=datetime.date.today().isoformat())
    args = parser.parse_args(argv)
    doc = json.loads(fingerprints.FILE.read_text(encoding="utf-8"))
    now = current()
    moved = []
    for name, pin in doc["pins"].items():
        new = now[name]
        same = new["sha256"] == pin["sha256"] and new.get("files", pin.get("files")) == pin.get("files")
        files = f" (files {pin.get('files')} -> {new['files']})" if "files" in new and new["files"] != pin.get("files") else ""
        print(f"{name}: {'unchanged' if same else 'MOVED'}  {pin['sha256']} -> {new['sha256']}{files}")
        if not same:
            moved.append(name)
    if not args.write:
        return 1 if moved else 0
    if moved and not args.reason.strip():
        parser.error("--write needs --reason: say why the pins moved")
    for name in moved:
        pin, new = doc["pins"][name], now[name]
        files = f" (files {pin.get('files')} -> {new['files']})" if "files" in new and new["files"] != pin.get("files") else ""
        pin["history"].append(f"{args.date}: {pin['sha256']} -> {new['sha256']}{files}. {args.reason.strip()}")
        pin["sha256"] = new["sha256"]
        if "files" in new:
            pin["files"] = new["files"]
    fingerprints.FILE.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
