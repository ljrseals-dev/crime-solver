from __future__ import annotations

from fastapi import APIRouter

from src.api import main as api_main

router = APIRouter(prefix="/api/analytics", tags=["analytics"])


@router.get("")
def analytics():
    incidents = api_main.state["engine"].incidents
    units = api_main.state["fleet"].units
    committed = sum(1 for u in units if u.status != "AVAILABLE")
    return {
        "avg_response_time_sec": 272,
        "active_calls": len([i for i in incidents if i.status != "RESOLVED"]),
        "units_committed_pct": round(100 * committed / max(len(units), 1), 1),
        "community_engagement_ratio_pct": 84,
        "queue_clearance_pct": 91,
        "call_volume": [12, 18, 22, 30, 27, 20, 16, 14],
    }
