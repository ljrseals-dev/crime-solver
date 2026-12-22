"""Multi-view bearing triangulation via weighted least squares."""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np


M_PER_DEG_LAT = 111_320.0


def _m_per_deg_lon(lat_deg: float) -> float:
    return 111_320.0 * math.cos(math.radians(lat_deg))


@dataclass
class BearingRay:
    lat: float
    lon: float
    bearing_deg: float
    weight: float = 1.0


@dataclass
class GeoFix:
    lat: float
    lon: float
    cep_m: float
    semi_major_m: float
    semi_minor_m: float
    orientation_deg: float
    residual_m: float
    used_rays: int


def _ray_to_local(lat0: float, lon0: float, lat: float, lon: float) -> tuple[float, float]:
    return (lon - lon0) * _m_per_deg_lon(lat0), (lat - lat0) * M_PER_DEG_LAT


def triangulate_bearings(rays: list[BearingRay], origin_lat: float, origin_lon: float) -> GeoFix:
    if len(rays) < 2:
        raise ValueError("need at least 2 rays")
    pts = []
    dirs = []
    weights = []
    for r in rays:
        x, y = _ray_to_local(origin_lat, origin_lon, r.lat, r.lon)
        pts.append((x, y))
        theta = math.radians(r.bearing_deg)
        # bearing 0 = north, clockwise
        dx = math.sin(theta)
        dy = math.cos(theta)
        dirs.append((dx, dy))
        weights.append(r.weight)
    A = np.zeros((2, 2))
    b = np.zeros(2)
    for (px, py), (dx, dy), w in zip(pts, dirs, weights):
        n = np.array([-dy, dx])
        P = np.eye(2) - np.outer(n, n)
        A += w * P
        b += w * (P @ np.array([px, py]))
    sol = np.linalg.solve(A, b)
    residuals = []
    for (px, py), (dx, dy) in zip(pts, dirs):
        n = np.array([-dy, dx])
        residuals.append(abs(float(n @ (sol - np.array([px, py])))))
    cov = np.linalg.inv(A)
    eigvals, eigvecs = np.linalg.eigh(cov)
    semi_major = math.sqrt(max(eigvals[-1], 0.0)) * 2.447
    semi_minor = math.sqrt(max(eigvals[0], 0.0)) * 2.447
    orientation = math.degrees(math.atan2(eigvecs[1, -1], eigvecs[0, -1])) % 180
    cep = 0.5 * (semi_major + semi_minor) * 0.5
    lat_fix = origin_lat + sol[1] / M_PER_DEG_LAT
    lon_fix = origin_lon + sol[0] / _m_per_deg_lon(origin_lat)
    return GeoFix(
        lat=round(float(lat_fix), 6),
        lon=round(float(lon_fix), 6),
        cep_m=round(float(cep), 2),
        semi_major_m=round(float(semi_major), 2),
        semi_minor_m=round(float(semi_minor), 2),
        orientation_deg=round(float(orientation), 1),
        residual_m=round(float(np.mean(residuals)), 2),
        used_rays=len(rays),
    )
