"""Interactive User Interface and Zones API for Demo."""

from fastapi import APIRouter
from fastapi.responses import HTMLResponse

from .index_html import INDEX_HTML
from .static_zones import TAXI_ZONES

router = APIRouter()


@router.get("/", response_class=HTMLResponse, include_in_schema=False)
async def index() -> HTMLResponse:
    """Serve the interactive web UI for riders, operators, and evaluators."""
    return HTMLResponse(content=INDEX_HTML)


@router.get("/zones", include_in_schema=False)
async def list_zones() -> list[dict]:
    """Return the list of TLC taxi zones for UI search and dropdowns."""
    return TAXI_ZONES
