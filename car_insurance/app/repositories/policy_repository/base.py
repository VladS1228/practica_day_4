from datetime import date
from uuid import UUID

from app.api.schemas.pagination_schemas import PaginatedResponse
from app.db.models import Policy
from typing import Protocol

class PolicyRepository(Protocol):
    def create_policy(self, policy: Policy) -> Policy: ...

    def has_valid_policy(
        self,
        car_id: UUID,
        date: date,
    ) -> bool: ...

    def get_by_car_id(
            self,
            car_id: UUID,
    ) -> list[Policy]: ...

    def get_policies(
            self,
            page: int,
            per_page: int,
            car_id: UUID | None = None,
            provider: str | None = None,
            start_date: date | None = None,
            end_date: date | None = None,
            status: str | None = None,
    ) -> PaginatedResponse: ...

    def get_active_policy(
            self,
            car_id: UUID,
    ) -> Policy | None: ...