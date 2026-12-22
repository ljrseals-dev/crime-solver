"""Acoustic TDOA hyperbolic multilateration (Gauss-Newton)."""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

SPEED_OF_SOUND = 343.0


@dataclass
class TdoaPair:
    a_lat: float
    a_lon: float
    b_lat: float
    b_lon: float
    tdoa_ms: float
    weight: float = 1.0


def solve_tdoa(pairs: list[TdoaPair], origin_lat: float, origin_lon: float, iters: int = 30) -> tuple[float, float, float]:
    if not pairs:
        raise ValueError("no tdoa pairs")
    m_lon = 111_320.0 * math.cos(math.radians(origin_lat))
    m_lat = 111_320.0

    def to_xy(lat: float, lon: float) -> np.ndarray:
        return np.array([(lon - origin_lon) * m_lon, (lat - origin_lat) * m_lat])

    A = np.array([to_xy(p.a_lat, p.a_lon) for p in pairs])
    B = np.array([to_xy(p.b_lat, p.b_lon) for p in pairs])
    d = np.array([p.tdoa_ms / 1000.0 * SPEED_OF_SOUND for p in pairs])
    x = np.mean(np.vstack([A, B]), axis=0)
    for _ in range(iters):
        rA = np.linalg.norm(x - A, axis=1) + 1e-9
        rB = np.linalg.norm(x - B, axis=1) + 1e-9
        f = (rB - rA) - d
        J = (B - x) / rB[:, None] - (A - x) / rA[:, None]
        dx, *_ = np.linalg.lstsq(J, -f, rcond=None)
        x = x + dx
        if np.linalg.norm(dx) < 1e-3:
            break
    resid = np.sqrt(np.mean(((np.linalg.norm(x - B, axis=1) - np.linalg.norm(x - A, axis=1)) - d) ** 2))
    lat = origin_lat + x[1] / m_lat
    lon = origin_lon + x[0] / m_lon
    return float(lat), float(lon), float(resid)
