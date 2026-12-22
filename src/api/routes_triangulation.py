from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

from src.triangulation.multi_view_geo import BearingRay, triangulate_bearings

router = APIRouter(prefix="/api/triangulation", tags=["triangulation"])


class RayIn(BaseModel):
    lat: float
    lon: float
    bearing_deg: float
    weight: float = 1.0


class TriangulateIn(BaseModel):
    origin_lat: float
    origin_lon: float
    rays: list[RayIn]


@router.post("/solve")
def solve(payload: TriangulateIn):
    rays = [BearingRay(**r.model_dump()) for r in payload.rays]
    fix = triangulate_bearings(rays, payload.origin_lat, payload.origin_lon)
    return fix.__dict__
