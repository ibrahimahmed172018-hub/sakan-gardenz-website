"""FastAPI application.

Every route lives under /api so it never clashes with the static site.
Add a feature by creating backend/routers/<name>.py and including it below.
"""

import logging

from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend import __version__
from backend.config import settings
from backend.routers import health, leads

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")


def create_app() -> FastAPI:
    # API docs are only exposed locally and on (login-protected) previews,
    # never on the public production site.
    show_docs = not settings.is_production
    app = FastAPI(
        title=settings.app_name,
        version=__version__,
        docs_url="/api/docs" if show_docs else None,
        redoc_url=None,
        openapi_url="/api/openapi.json" if show_docs else None,
    )

    if settings.cors_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_origins,
            allow_methods=["GET", "POST"],
            allow_headers=["Content-Type"],
        )

    api = APIRouter(prefix="/api")
    api.include_router(health.router)
    api.include_router(leads.router)
    app.include_router(api)
    return app


app = create_app()
