from uuid import UUID

from sqlalchemy.orm import Session

from datetime import date
from sqlalchemy import select
from app.db.models import Policy
from app.repositories.policy_repository.base import PolicyRepository
from app.repositories.paginator import PaginationRepositoryMixin

class SqlAlchemyPolicyRepository(PaginationRepositoryMixin,
    PolicyRepository,):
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

    def get_policies(
            self,
            page: int,
            per_page: int,
            car_id: UUID | None = None,
            provider: str | None = None,
            start_date: date | None = None,
            end_date: date | None = None,
            status: str | None = None,
    ):
        statement = select(Policy)

        if car_id is not None:
            statement = statement.where(Policy.car_id == car_id)

        if provider is not None:
            statement = statement.where(Policy.provider.ilike(f"%{provider}%"))

        if start_date is not None:
            statement = statement.where(Policy.start_date >= start_date)

        if end_date is not None:
            statement = statement.where(Policy.end_date <= end_date)

        if status is not None:
            statement = statement.where(Policy.status == status)

        statement = statement.order_by(Policy.start_date)

        return self.paginate_query(
            statement,
            page=page,
            per_page=per_page,
        )

    def get_active_policy(
            self,
            car_id: UUID,
    ) -> Policy | None:
        today = date.today()

        statement = (
            select(Policy)
            .where(
                Policy.car_id == car_id,
                Policy.start_date <= today,
                Policy.end_date >= today,
            )
        )

        return self.db.scalar(statement)