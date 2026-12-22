"""CAD / 911 call bridge with deterministic simulator."""
from __future__ import annotations

import random
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class CadCall:
    call_id: str
    code: int
    incident_type: str
    lat: float
    lon: float
    label: str
    timestamp_utc: str


INCIDENT_TYPES = [
    (3, "IN PROGRESS DISTURBANCE"),
    (2, "TRAFFIC COLLISION"),
    (1, "COMMERCIAL ALARM"),
    (3, "REPORTED TRESPASS / PROPERTY CRIME"),
    (1, "SUSPICIOUS VEHICLE"),
    (1, "RESIDENTIAL ALARM"),
]


class CadBridge:
    def __init__(self, seed: int = 42):
        self.rng = random.Random(seed)
        self._seq = 4100

    def simulate_call(self) -> CadCall:
        self._seq += 1
        code, itype = self.rng.choice(INCIDENT_TYPES)
        lat = 35.1495 + self.rng.uniform(-0.04, 0.04)
        lon = -90.0490 + self.rng.uniform(-0.04, 0.04)
        return CadCall(
            call_id=f"#{self._seq}",
            code=code,
            incident_type=itype,
            lat=round(lat, 5),
            lon=round(lon, 5),
            label=f"{self.rng.randint(100, 999)} {self.rng.choice(['N. Oak St','River Rd','Commerce Ave','Union Ave','Poplar Ave'])}",
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
        )
