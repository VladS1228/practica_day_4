from typing import List
from uuid import UUID

from app.utils.enums.car_category import CarCategory
# Asigură-te că importul de mai jos corespunde cu structura ta de foldere
from app.repositories.car_repository.base import CarRepository


class CarService:
    # 1. Constructorul: Aici "injectăm" repository-ul creat de tine ca să poată fi folosit
    def __init__(self, car_repository: CarRepository):
        self.car_repository = car_repository

    # 2. Endpoint-ul tău vechi pentru categorii
    def get_categories(self) -> List[str]:
        return [category.value for category in CarCategory]

    # 3. Noul "pod" care leagă Router-ul de Repository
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