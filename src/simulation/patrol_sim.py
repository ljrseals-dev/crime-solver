"""Patrol unit simulation: movement, ETA, dispatch."""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field


@dataclass
class PatrolUnit:
    unit_id: str
    unit_type: str
    sector: str
    status: str
    lat: float
    lon: float
    eta_sec: float = 0.0
    assigned_incident: str | None = None
    officers: str = ""


def move_toward(unit: PatrolUnit, target_lat: float, target_lon: float, dt_sec: float, speed_mps: float = 14.0) -> None:
    dlat = target_lat - unit.lat
    dlon = target_lon - unit.lon
    m_per_deg_lat = 111_320.0
    m_per_deg_lon = 111_320.0 * math.cos(math.radians(unit.lat))
    dx = dlon * m_per_deg_lon
    dy = dlat * m_per_deg_lat
    dist = math.hypot(dx, dy)
    if dist < 1.0:
        unit.lat, unit.lon = target_lat, target_lon
        unit.eta_sec = 0.0
        return
    step = min(dist, speed_mps * dt_sec)
    frac = step / dist
    unit.lat += dlat * frac
    unit.lon += dlon * frac
    unit.eta_sec = max(0.0, unit.eta_sec - dt_sec)


class PatrolFleet:
    def __init__(self, seed: int = 42):
        self.rng = random.Random(seed)
        self.units: list[PatrolUnit] = self._seed_units()

    def _seed_units(self) -> list[PatrolUnit]:
        templates = [
            ("P-102", "Sector Patrol", "Sector 4", "ON SCENE", 35.1482, -90.0511, "Officer J. Miller / K. Chen"),
            ("P-204", "Sector Patrol", "Sector 4", "EN ROUTE (Code 3)", 35.1501, -90.0470, "Officer A. Patel"),
            ("P-315", "Sector Patrol", "Sector 4", "EN ROUTE (Code 1)", 35.1520, -90.0455, "Officer L. Gomez"),
            ("T-410", "Traffic Enforcement", "Sector 4", "EN ROUTE (Code 2)", 35.1460, -90.0530, "Officer R. Singh"),
            ("AIR-1", "Air Support", "Sector 4", "AIRBORNE / ORBITING", 35.1490, -90.0490, "Pilot M. Brooks"),
            ("K9-1", "Canine Unit", "Sector 4", "AVAILABLE", 35.1512, -90.0522, "Handler C. Reed"),
            ("S-12", "Shift Supervisor", "Sector 4", "ON SCENE", 35.1485, -90.0508, "Sgt. D. Kim"),
            ("P-118", "Sector Patrol", "Sector 5", "DISPATCHED", 35.1450, -90.0480, "Officer T. Alvarez"),
        ]
        units = []
        for uid, utype, sector, status, lat, lon, officers in templates:
            units.append(PatrolUnit(uid, utype, sector, status, lat, lon, 0.0, None, officers))
        return units

    def available_for(self, code: int) -> list[PatrolUnit]:
        need = 2 if code >= 3 else 1
        avail = [u for u in self.units if u.status in ("AVAILABLE", "EN ROUTE (Code 1)")]
        return avail[:need]
