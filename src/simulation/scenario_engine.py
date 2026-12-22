"""Rush-hour scenario generator."""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from datetime import datetime, timezone

from src.ingest.cad_911_bridge import CadBridge, CadCall
from src.simulation.patrol_sim import PatrolFleet


@dataclass
class Incident:
    incident_id: str
    code: int
    type: str
    status: str
    lat: float
    lon: float
    label: str
    assigned_units: list[str] = field(default_factory=list)
    created_utc: str = ""
    fix_id: str | None = None
    solver_score: float = 0.0


class ScenarioEngine:
    def __init__(self, seed: int = 42, fleet: PatrolFleet | None = None):
        self.rng = random.Random(seed)
        self.cad = CadBridge(seed)
        self.fleet = fleet or PatrolFleet(seed)
        self.incidents: list[Incident] = []

    def inject(self) -> Incident:
        call: CadCall = self.cad.simulate_call()
        inc = Incident(
            incident_id=call.call_id,
            code=call.code,
            type=call.incident_type,
            status="REPORTED",
            lat=call.lat,
            lon=call.lon,
            label=call.label,
            created_utc=datetime.now(timezone.utc).isoformat(),
        )
        units = self.fleet.available_for(call.code)
        for u in units:
            u.assigned_incident = inc.incident_id
            u.status = f"EN ROUTE (Code {call.code})"
            inc.assigned_units.append(u.unit_id)
        if inc.assigned_units:
            inc.status = "DISPATCHED"
        self.incidents.append(inc)
        return inc
