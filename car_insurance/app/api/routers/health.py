from fastapi import APIRouter
from pydantic import BaseModel

class HealthResponse(BaseModel):
    status: str

health_router = APIRouter(prefix="/health", tags=["health"])

@health_router.get(
    "",
    response_model=HealthResponse,
)
def get_health_status():
    return {"status": "ok"}

