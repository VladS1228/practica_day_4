from uuid import UUID

from datetime import date
from fastapi import APIRouter, Depends, Query, status
from app.api.deps import get_car_service, get_policy_service, get_claim_service, get_history_service
from app.api.responses import error_responses
from app.api.schemas.car_schemas import CarResponseSchema, CarCreate
from app.api.schemas.claim_schemas import ClaimResponse, ClaimCreate
from app.api.schemas.history_schemas import CarHistoryResponse
from app.api.schemas.pagination_schemas import PaginatedResponse
from app.api.schemas.policy_schemas import InsuranceValidityResponse, PolicyCreate, PolicyResponse
from app.services.car_service import CarService
from app.services.claim_service import ClaimService
from app.services.history_service import HistoryService
from app.services.policy_service import PolicyService
from app.utils.enums.car_category import CarCategory

cars_router = APIRouter(prefix="/api/cars", tags=["Cars"])


@cars_router.get(
    "",
    response_model=PaginatedResponse[CarResponseSchema],
    summary="Get cars",
    description=(
        "Retrieves cars with their current owner information. "
        "Can filter by make, model, category, or owner ID."
    ),
    responses=error_responses(400, 500),
)
def get_cars(
    page: int = Query(default=1, ge=1),
    per_page: int = Query(default=50, ge=1, le=100),
    make: str | None = Query(default=None, max_length=50),
    model: str | None = Query(default=None, max_length=50),
    category: CarCategory | None = Query(default=None),
    owner_id: UUID | None = Query(default=None),
    car_service: CarService = Depends(get_car_service),
) -> PaginatedResponse[CarResponseSchema]:
    return car_service.get_cars(
        page=page,
        per_page=per_page,
        make=make,
        model=model,
        category=category,
        owner_id=owner_id,
    )

@cars_router.get(
    "/{car_id}",
    response_model=CarResponseSchema,
    summary="Get car by id",
    responses=error_responses(404, 500),
)
def get_car(
    car_id: UUID,
    car_service: CarService = Depends(get_car_service),
):
    return car_service.get_car(car_id)

@cars_router.get(
    "/cars-categories",
    response_model=list[str],
    summary="Get car categories",
    description="Return all cars with their current owner information.",
    responses=error_responses(500),
)
def get_car_categories(
    car_service: CarService = Depends(get_car_service),
) -> list[str]:
    return car_service.get_categories()
@cars_router.get(
    "/{car_id}/insurance-valid",
    response_model=InsuranceValidityResponse,
)
def check_insurance_validity(
    car_id: UUID,
    date: date = Query(...),
    policy_service: PolicyService = Depends(get_policy_service),
):
    return policy_service.check_insurance_validity(
        car_id,
        date,
    )

@cars_router.post(
    "/{car_id}/claims",
    response_model=ClaimResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_claim(
    car_id: UUID,
    claim_data: ClaimCreate,
    claim_service: ClaimService = Depends(get_claim_service),
):
    return claim_service.create_claim(
        car_id,
        claim_data,
    )

@cars_router.get(
    "/{car_id}/history",
    response_model=list[CarHistoryResponse],
)
def get_car_history(
    car_id: UUID,
    history_service: HistoryService = Depends(get_history_service),
):
    return history_service.get_history(car_id)

@cars_router.delete(
    "/{car_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete car",
    description=(
        "Deletes a car by ID. "
        "All policies and claims associated with the car are deleted as well."
    ),
    responses=error_responses(404, 500),
)
def delete_car(
    car_id: UUID,
    car_service: CarService = Depends(get_car_service),
) -> None:
    car_service.delete_car(car_id)

@cars_router.post(
    "",
    response_model=CarResponseSchema,
    status_code=status.HTTP_201_CREATED,
    responses=error_responses(400, 404, 409, 500),
)
def create_car(
    car_data: CarCreate,
    car_service: CarService = Depends(get_car_service),
):
    return car_service.create_car(car_data)


@cars_router.post(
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
