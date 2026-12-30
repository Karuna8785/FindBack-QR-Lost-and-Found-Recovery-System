"""FindBack FastAPI application entrypoint."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import init_db
from app.routers import admin, analytics, auth, items, messages, qr, reports, verification

settings = get_settings()


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Initialize database schema on startup."""
    init_db()
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Privacy-protected QR-based lost & found recovery platform.",
    lifespan=lifespan,
)

origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins or ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(items.router)
app.include_router(qr.router)
app.include_router(reports.router)
app.include_router(messages.router)
app.include_router(verification.router)
app.include_router(analytics.router)
app.include_router(admin.router)


@app.get("/health", tags=["Health"])
def health_check():
    """Service liveness endpoint."""
    return {"status": "ok", "service": "FindBack API", "version": settings.app_version}
