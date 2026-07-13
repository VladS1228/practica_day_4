from uuid import UUID

from fastapi import APIRouter, Depends, Query
from app.api.deps import get_car_service
from app.api.responses import error_responses
from app.api.schemas.car_schemas import CarResponseSchema
from app.api.schemas.pagination_schemas import PaginatedResponse
from app.services.car_service import CarService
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
