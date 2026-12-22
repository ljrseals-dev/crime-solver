from __future__ import annotations

from fastapi import APIRouter

from src.api import main as api_main

router = APIRouter(prefix="/api/units", tags=["units"])


@router.get("")
def list_units():
    return [u.__dict__ for u in api_main.state["fleet"].units]
