from __future__ import annotations

from fastapi import APIRouter

from src.api import main as api_main

router = APIRouter(prefix="/api/incidents", tags=["incidents"])


@router.get("")
def list_incidents():
    return [i.__dict__ for i in api_main.state["engine"].incidents]


@router.post("/{incident_id}/dispatch")
def dispatch(incident_id: str):
    for inc in api_main.state["engine"].incidents:
        if inc.incident_id == incident_id:
            inc.status = "DISPATCHED"
            return inc.__dict__
    return {"error": "not_found"}
