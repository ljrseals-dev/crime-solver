"""FastAPI app + WebSocket live stream."""
from __future__ import annotations

import asyncio
import json
from datetime import datetime, timezone
from typing import Any

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from src.api.routes_incidents import router as incidents_router
from src.api.routes_triangulation import router as triangulation_router
from src.api.routes_units import router as units_router
from src.api.routes_analytics import router as analytics_router
from src.audit.provenance_ledger import ProvenanceLedger
from src.simulation.scenario_engine import ScenarioEngine
from src.simulation.patrol_sim import PatrolFleet

app = FastAPI(title="Memphis Crime Triangulation Dashboard", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

state: dict[str, Any] = {
    "seed": 42,
    "paused": False,
    "speed": 1.0,
    "sim_clock": datetime.now(timezone.utc),
    "fleet": PatrolFleet(42),
    "ledger": ProvenanceLedger("artifacts/provenance.jsonl"),
}
state["engine"] = ScenarioEngine(42, state["fleet"])

app.include_router(incidents_router)
app.include_router(triangulation_router)
app.include_router(units_router)
app.include_router(analytics_router)


@app.get("/api/health")
def health():
    return {"status": "ok", "sim_clock": state["sim_clock"].isoformat(), "paused": state["paused"]}


@app.post("/api/sim/inject")
def inject():
    inc = state["engine"].inject()
    state["ledger"].append("incident_injected", {"incident_id": inc.incident_id, "code": inc.code})
    return inc.__dict__


@app.post("/api/sim/pause")
def pause():
    state["paused"] = True
    return {"paused": True}


@app.post("/api/sim/resume")
def resume():
    state["paused"] = False
    return {"paused": False}


@app.post("/api/sim/speed/{factor}")
def speed(factor: float):
    state["speed"] = max(0.1, min(16.0, factor))
    return {"speed": state["speed"]}


@app.post("/api/sim/reset")
def reset():
    state["fleet"] = PatrolFleet(state["seed"])
    state["engine"] = ScenarioEngine(state["seed"], state["fleet"])
    state["sim_clock"] = datetime.now(timezone.utc)
    return {"reset": True}


@app.websocket("/ws/live")
async def ws_live(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            if not state["paused"]:
                state["sim_clock"] = state["sim_clock"].replace(microsecond=state["sim_clock"].microsecond)
            payload = {
                "sim_clock": state["sim_clock"].isoformat(),
                "paused": state["paused"],
                "speed": state["speed"],
                "incidents": [i.__dict__ for i in state["engine"].incidents[-20:]],
                "units": [u.__dict__ for u in state["fleet"].units],
            }
            await ws.send_text(json.dumps(payload, default=str))
            await asyncio.sleep(1.0)
    except WebSocketDisconnect:
        return
