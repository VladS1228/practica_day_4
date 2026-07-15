from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, status, Query

from app.api.deps import get_policy_service
from app.api.responses import error_responses
from app.api.schemas.pagination_schemas import PaginatedResponse
from app.api.schemas.policy_schemas import PolicyCreate, PolicyResponse
from app.services.policy_service import PolicyService


policies_router = APIRouter(
    prefix="/api/policies",
    tags=["Policies"],
)

@policies_router.get(
    "",
    response_model=PaginatedResponse[PolicyResponse],
    summary="Get policies",
    responses=error_responses(400, 500),
)
def get_policies(
    page: int = Query(default=1, ge=1),
    per_page: int = Query(default=50, ge=1, le=100),
    car_id: UUID | None = Query(default=None),
    provider: str | None = Query(default=None),
    start_date: date | None = Query(default=None),
    end_date: date | None = Query(default=None),
    status: str | None = Query(default=None),
    policy_service: PolicyService = Depends(get_policy_service),
):
    return policy_service.get_policies(
        page=page,
        per_page=per_page,
        car_id=car_id,
        provider=provider,
        start_date=start_date,
        end_date=end_date,
        status=status,
    )

@policies_router.get(
    "/activepolicy",
    response_model=PolicyResponse,
    responses=error_responses(404, 500),
)
def get_active_policy(
    car_id: UUID = Query(...),
    policy_service: PolicyService = Depends(get_policy_service),
):
    return policy_service.get_active_policy(car_id)