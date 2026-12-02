"""Append-only, hash-chained audit log (JSON lines): one record per gateway decision, no sensitive values.

Each record carries the hash of the previous one, so deleting or editing any line breaks the chain from that point;
`govkit verify-audit` finds the first broken record. Records hold counts and classes ("2 email masked"), never the
values themselves, so the log can be kept and shown to auditors without becoming a data store of its own.
"""

from __future__ import annotations

import hashlib
import json
import os
import threading
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_lock = threading.Lock()
GENESIS = "0" * 64


def path() -> Path:
    return Path(os.environ.get("GOVKIT_AUDIT", ROOT / "state" / "audit.jsonl"))


def _digest(record: dict) -> str:
    body = {k: v for k, v in record.items() if k != "hash"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _last(p: Path) -> tuple[int, str]:
    if not p.exists() or p.stat().st_size == 0:
        return 0, GENESIS
    with p.open("rb") as f:
        f.seek(0, os.SEEK_END)
        size, block, data = f.tell(), 4096, b""
        while size > 0 and data.count(b"\n") < 2:
            step = min(block, size)
            size -= step
            f.seek(size)
            data = f.read(step) + data
    last = json.loads(data.strip().splitlines()[-1])
    return last["seq"], last["hash"]


def write(**fields) -> dict:
    p = path()
    p.parent.mkdir(parents=True, exist_ok=True)
    with _lock:
        seq, prev = _last(p)
        rec = {"seq": seq + 1, "ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds"), **fields, "prev": prev}
        rec["hash"] = _digest(rec)
        with p.open("a") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def verify(p: Path | None = None) -> tuple[bool, int, str]:
    """(intact, records checked, message). Stops at the first record whose hash or link doesn't match."""
    p = p or path()
    if not p.exists():
        return True, 0, "no audit log yet"
    prev, n = GENESIS, 0
    for line_no, line in enumerate(p.read_text().splitlines(), 1):
        rec = json.loads(line)
        if rec.get("prev") != prev or rec.get("hash") != _digest(rec) or rec.get("seq") != line_no:
            return False, n, f"chain broken at record {line_no}: it was edited, removed or reordered"
        prev, n = rec["hash"], n + 1
    return True, n, f"{n} records, chain intact"
