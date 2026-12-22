"""Covariance-weighted Bayesian sensor fusion."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class FixEstimate:
    lat: float
    lon: float
    sigma_m: float
    quality_score: float
    sources: list[str]


def fuse_fixes(fixes: list[FixEstimate]) -> FixEstimate:
    if not fixes:
        raise ValueError("no fixes to fuse")
    weights = np.array([1.0 / max(f.sigma_m ** 2, 1e-6) for f in fixes])
    w = weights / weights.sum()
    lat = float(np.sum([f.lat * wi for f, wi in zip(fixes, w)]))
    lon = float(np.sum([f.lon * wi for f, wi in zip(fixes, w)]))
    sigma = float(np.sqrt(1.0 / weights.sum()))
    quality = float(np.clip(1.0 - sigma / 50.0, 0.0, 1.0))
    sources = sorted({s for f in fixes for s in f.sources})
    return FixEstimate(round(lat, 6), round(lon, 6), round(sigma, 2), round(quality, 3), sources)
