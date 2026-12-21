"""The pinned fingerprints, read from tests/fingerprints.json (one place, refreshed by evals/refresh_fingerprints.py)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "tests" / "fingerprints.json"


def pins() -> dict:
    return json.loads(FILE.read_text(encoding="utf-8"))["pins"]


def pin(name: str) -> str:
    """The pinned SHA-256 for one fingerprint."""
    return pins()[name]["sha256"]


def pinned_files(name: str) -> int:
    """The pinned file count for a package fingerprint."""
    return pins()[name]["files"]


PACKAGES = {"policy_package": "src/secondsignal/", "harness_package": "src/secondsignal_harness/"}


def package_digest(package: str) -> tuple[int, str]:
    """The complete source inventory of one package: its file count, and one SHA-256 over every path and every byte."""
    files = sorted((path for path in (ROOT / package).rglob("*")
                    if path.is_file() and "__pycache__" not in path.parts),
                   key=lambda path: path.relative_to(ROOT).as_posix())
    digest = hashlib.sha256()
    for path in files:
        digest.update(path.relative_to(ROOT).as_posix().encode() + bytes([0])
                      + hashlib.sha256(path.read_bytes()).digest())
    return len(files), digest.hexdigest()
