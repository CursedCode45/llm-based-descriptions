from fastapi import APIRouter
from app.models.schemas.health import HealthResponse


router = APIRouter(prefix="/health", tags=["health"])


@router.get(path="", response_model=HealthResponse, summary="Health check", tags=['health'])
def health() -> HealthResponse:
    return HealthResponse(status="ok")
