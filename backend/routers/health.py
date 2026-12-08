from fastapi import APIRouter

from backend import __version__
from backend.config import settings
from backend.schemas import Health

router = APIRouter(tags=["health"])


@router.get("/health", response_model=Health)
def health() -> Health:
    """Quick check that the API is up."""
    return Health(app=settings.app_name, version=__version__, environment=settings.environment)
