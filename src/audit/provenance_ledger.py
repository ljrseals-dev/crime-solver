"""Append-only hash-chained provenance ledger."""
from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class LedgerEntry:
    index: int
    ts_utc: float
    kind: str
    payload: dict
    prev_hash: str
    hash: str


class ProvenanceLedger:
    def __init__(self, path: str | Path = "artifacts/provenance.jsonl"):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._entries: list[LedgerEntry] = []
        self._last_hash = "GENESIS"

    def _hash(self, body: dict) -> str:
        raw = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
        return hashlib.sha256(raw).hexdigest()

    def append(self, kind: str, payload: dict) -> LedgerEntry:
        idx = len(self._entries)
        ts = time.time()
        body = {"index": idx, "ts_utc": ts, "kind": kind, "payload": payload, "prev_hash": self._last_hash}
        h = self._hash(body)
        entry = LedgerEntry(idx, ts, kind, payload, self._last_hash, h)
        self._entries.append(entry)
        self._last_hash = h
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"index": idx, "ts_utc": ts, "kind": kind, "payload": payload, "prev_hash": entry.prev_hash, "hash": h}) + "\n")
        return entry

    def verify(self) -> bool:
        prev = "GENESIS"
        for e in self._entries:
            body = {"index": e.index, "ts_utc": e.ts_utc, "kind": e.kind, "payload": e.payload, "prev_hash": prev}
            if self._hash(body) != e.hash:
                return False
            prev = e.hash
        return True

    @property
    def entries(self) -> list[LedgerEntry]:
        return list(self._entries)
