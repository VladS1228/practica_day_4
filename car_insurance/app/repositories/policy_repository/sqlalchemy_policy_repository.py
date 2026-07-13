from uuid import UUID

from sqlalchemy.orm import Session

from datetime import date
from sqlalchemy import select
from app.db.models import Policy
from app.repositories.policy_repository.base import PolicyRepository


class SqlAlchemyPolicyRepository(PolicyRepository):
    def __init__(self, db: Session):
        self.db = db

    def create_policy(self, policy: Policy) -> Policy:
        self.db.add(policy)
        self.db.commit()
        self.db.refresh(policy)

        return policy

    def has_valid_policy(
            self,
            car_id: UUID,
            date: date,
    ) -> bool:
        statement = (
            select(Policy)
            .where(
                Policy.car_id == car_id,
                Policy.start_date <= date,
                Policy.end_date >= date,
            )
        )

        return self.db.scalar(statement) is not None

    def get_by_car_id(
            self,
            car_id: UUID,
    ) -> list[Policy]:
        statement = (
            select(Policy)
            .where(Policy.car_id == car_id)
            .order_by(Policy.start_date)
        )

        return list(self.db.scalars(statement).all())