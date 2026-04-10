"""FastAPI application setup."""

from __future__ import annotations

import os
import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from anonymisointi.api.routes import router


def _find_static_dir() -> Path | None:
    """Find the built React frontend directory.

    Checks in order:
    1. PyInstaller frozen bundle (_MEIPASS/web_dist)
    2. web/dist relative to project root (development)
    """
    # Frozen app: static files bundled by PyInstaller
    if getattr(sys, "frozen", False):
        meipass = Path(getattr(sys, "_MEIPASS", ""))
        candidate = meipass / "web_dist"
        if candidate.is_dir():
            return candidate

    # Development: web/dist relative to project root
    project_root = Path(__file__).resolve().parents[3]
    candidate = project_root / "web" / "dist"
    if candidate.is_dir():
        return candidate

    return None


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="Parturoija API",
        description="PII pseudonymization API for transcripts",
        version="0.1.0",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(router)

    # Serve built React frontend if available
    static_dir = _find_static_dir()
    if static_dir:
        app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="frontend")

    return app


app = create_app()
