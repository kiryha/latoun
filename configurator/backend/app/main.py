"""FastAPI application entrypoint for the Latoun configurator backend."""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from .config import settings
from .database import init_database
from .errors import ConfiguratorError
from .routes import (
    assignment_state_routes,
    catalog_routes,
    finish_scheme_routes,
    material_assignment_routes,
    material_routes,
    render_routes,
    wall_plate_manifest_routes,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Ensure tables exist even if the seed script has not been run yet.
    init_database()
    yield


app = FastAPI(
    title="Latoun Configurator", version="0.1.0", lifespan=lifespan,
    docs_url=None if settings.read_only else "/docs",
    redoc_url=None if settings.read_only else "/redoc",
    openapi_url=None if settings.read_only else "/openapi.json",
)


@app.middleware("http")
async def public_preview_access(request: Request, call_next):
    # Only these API operations are needed by the public Assembly viewer.
    # Default deny also protects future admin endpoints and conversion tools.
    if settings.read_only and (
        request.url.path == "/api" or request.url.path.startswith("/api/")
    ):
        allowed = {
            ("GET", "/api/health"),
            ("GET", "/api/catalog"),
            ("POST", "/api/render/resolve"),
        }
        if (request.method, request.url.path) not in allowed:
            return JSONResponse(
                status_code=403,
                content={"message": "This online preview is read-only."},
            )
    response = await call_next(request)
    if settings.frontend_dist:
        # Model filenames are stable across releases; never reuse an older GLB.
        response.headers["Cache-Control"] = "no-store"
    return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(ConfiguratorError)
async def configurator_error_handler(
    _request: Request, exc: ConfiguratorError
) -> JSONResponse:
    """Surface domain errors as JSON with a clear message; never fail silently."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.__class__.__name__, "message": exc.message},
    )


app.include_router(catalog_routes.router)
app.include_router(render_routes.router)
app.include_router(assignment_state_routes.router)
app.include_router(material_routes.router)
app.include_router(finish_scheme_routes.router)
app.include_router(material_assignment_routes.router)
app.include_router(wall_plate_manifest_routes.router)


if settings.frontend_dist:
    # Register after the API routers so /api stays on FastAPI.
    app.mount(
        "/", StaticFiles(directory=settings.frontend_dist, html=True), name="frontend"
    )
else:
    @app.get("/")
    def root() -> dict[str, str]:
        return {"service": "latoun-configurator", "docs": "/docs"}
