from typing import List
from uuid import UUID

from app.api.schemas.car_schemas import CarCreate
from app.db.models import Car
from app.exceptions.car_exceptions import CarVinAlreadyExistsError
from app.repositories.owner_repository.base import OwnerRepository
from app.utils.enums.car_category import CarCategory
from app.repositories.car_repository.base import CarRepository


class CarService:
    def __init__(
        self,
        car_repository: CarRepository,
        owner_repository: OwnerRepository,
    ):
        self.car_repository = car_repository
        self.owner_repository = owner_repository

    def get_categories(self) -> List[str]:
        return [category.value for category in CarCategory]

    def get_cars(
        self,
        page: int,
        per_page: int,
        make: str | None = None,
        model: str | None = None,
        category: CarCategory | None = None,
        owner_id: UUID | None = None,
    ):
        return self.car_repository.get_cars(
            page=page,
            per_page=per_page,
            make=make,
            model=model,
            category=category,
            owner_id=owner_id,
        )

    def get_car(self, car_id: UUID):
        return self.car_repository.get_car_by_id(car_id)

    def delete_car(self, car_id: UUID) -> None:
        car = self.car_repository.get_car_by_id(car_id)

        self.car_repository.delete_car(car)

    def create_car(self, request: CarCreate) -> Car:
        self.owner_repository.get_by_id(request.owner_id)

        existing_car = self.car_repository.get_by_vin(request.vin)

        if existing_car:
            raise CarVinAlreadyExistsError(request.vin)

        car = Car(
            vin=request.vin,
            make=request.make,
            model=request.model,
            year_of_manufacture=request.year_of_manufacture,
            category=request.category,
            cc=request.cc,
            power=request.power,
            owner_id=request.owner_id,
        )

        return self.car_repository.create_car(car)
