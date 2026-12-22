"""Acoustic array ingestion with TDOA pair generation."""
from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass
class AcousticTdoa:
    pair_id: str
    sensor_a: str
    sensor_b: str
    tdoa_ms: float
    confidence: float


class AcousticIngest:
    def __init__(self, seed: int = 42):
        self.rng = random.Random(seed)
        self._seq = 0

    def simulate_pair(self, sector: str) -> AcousticTdoa:
        self._seq += 1
        return AcousticTdoa(
            pair_id=f"AUD-{sector.split()[-1]}-{self._seq:03d}",
            sensor_a=f"AUD-{sector.split()[-1]}-009",
            sensor_b=f"AUD-{sector.split()[-1]}-014",
            tdoa_ms=round(self.rng.uniform(-250, 250), 2),
            confidence=round(self.rng.uniform(0.6, 0.95), 3),
        )
