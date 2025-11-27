"""Concierge API - Virtual Concierge & Maintenance Reporter"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import locations_router, issues_router

app = FastAPI(
    title="Concierge API",
    description="Virtual Concierge & Maintenance Reporter API",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(locations_router)
app.include_router(issues_router)


@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "service": "concierge-api",
        "version": "1.0.0",
        "status": "healthy",
    }


@app.get("/health")
async def health():
    """Detailed health check."""
    return {
        "status": "healthy",
        "database": "mock" if settings.use_mock_db else "postgresql",
        "environment": settings.environment,
    }
