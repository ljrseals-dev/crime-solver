"""MO / location / time-window clustering."""
from __future__ import annotations

import math
from dataclasses import dataclass


def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6_371_000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


@dataclass
class IncidentPoint:
    incident_id: str
    lat: float
    lon: float
    type: str
    ts_epoch: float


def find_clusters(points: list[IncidentPoint], radius_m: float = 150.0, window_sec: float = 2700.0) -> list[list[IncidentPoint]]:
    clusters: list[list[IncidentPoint]] = []
    for p in points:
        placed = False
        for c in clusters:
            ref = c[0]
            if p.type == ref.type and haversine_m(p.lat, p.lon, ref.lat, ref.lon) <= radius_m and abs(p.ts_epoch - ref.ts_epoch) <= window_sec:
                c.append(p)
                placed = True
                break
        if not placed:
            clusters.append([p])
    return clusters
