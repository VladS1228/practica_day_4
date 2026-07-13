from uuid import UUID

from datetime import date
from app.api.schemas.policy_schemas import PolicyCreate, InsuranceValidityResponse
from app.db.models import Policy
from app.repositories.car_repository.base import CarRepository
from app.repositories.policy_repository.base import PolicyRepository
from app.db.models import PolicyStatus

class PolicyService:
    def __init__(
        self,
        policy_repository: PolicyRepository,
        car_repository: CarRepository,
    ):
        self.policy_repository = policy_repository
        self.car_repository = car_repository

    def create_policy(
        self,
        car_id: UUID,
        request: PolicyCreate,
    ) -> Policy:
        car = self.car_repository.get_car_by_id(car_id)

        policy = Policy(
            car_id=car.id,
            provider=request.provider,
            start_date=request.start_date,
            end_date=request.end_date,
            paid_amount=request.paid_amount,
            status=PolicyStatus.ACTIVE,
        )

        return self.policy_repository.create_policy(policy)

    def check_insurance_validity(
            self,
            car_id: UUID,
            date: date,
    ) -> InsuranceValidityResponse:
        self.car_repository.get_car_by_id(car_id)

        valid = self.policy_repository.has_valid_policy(
            car_id,
            date,
        )

        return InsuranceValidityResponse(
            car_id=car_id,
            date=date,
            valid=valid,
        )