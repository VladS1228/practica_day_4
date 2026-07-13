from datetime import date
from uuid import UUID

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