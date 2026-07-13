from uuid import UUID

from fastapi import APIRouter, Depends, status

from app.api.deps import get_policy_service
from app.api.responses import error_responses
from app.api.schemas.policy_schemas import PolicyCreate, PolicyResponse
from app.services.policy_service import PolicyService


policies_router = APIRouter(
    prefix="/api/cars",
    tags=["Policies"],
)


@policies_router.post(
    "/{car_id}/policies",
    response_model=PolicyResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create insurance policy",
    description=(
        "Create a new insurance policy for an existing car."
    ),
    responses=error_responses(404, 422, 500),
)
def create_policy(
    car_id: UUID,
    policy_data: PolicyCreate,
    policy_service: PolicyService = Depends(get_policy_service),
):
    
    return policy_service.create_policy(car_id, policy_data)