"""Uncertainty helpers (CEP / ellipse)."""
from __future__ import annotations

import math


def cep_from_ellipse(semi_major_m: float, semi_minor_m: float) -> float:
    return round(0.5887 * (semi_major_m + semi_minor_m), 2)


def ellipse_area_km2(semi_major_m: float, semi_minor_m: float) -> float:
    return round(math.pi * semi_major_m * semi_minor_m / 1e6, 6)
