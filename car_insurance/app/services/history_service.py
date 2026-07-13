from uuid import UUID

from app.api.schemas.history_schemas import CarHistoryResponse
from app.repositories.car_repository.base import CarRepository
from app.repositories.policy_repository.base import PolicyRepository
from app.repositories.claim_repository.base import ClaimRepository


class HistoryService:

    def __init__(
        self,
        car_repository: CarRepository,
        policy_repository: PolicyRepository,
        claim_repository: ClaimRepository,
    ):
        self.car_repository = car_repository
        self.policy_repository = policy_repository
        self.claim_repository = claim_repository


    def get_history(
        self,
        car_id: UUID,
    ) -> list[CarHistoryResponse]:

        self.car_repository.get_car_by_id(car_id)

        policies = self.policy_repository.get_by_car_id(car_id)
        claims = self.claim_repository.get_by_car_id(car_id)

        history = []


        for policy in policies:
            history.append(
                CarHistoryResponse(
                    type="POLICY",
                    policy_id=policy.id,
                    start_date=policy.start_date,
                    end_date=policy.end_date,
                    provider=policy.provider,
                    paid_amount=policy.paid_amount,
                    status=policy.status,
                )
            )


        for claim in claims:
            history.append(
                CarHistoryResponse(
                    type="CLAIM",
                    claim_id=claim.id,
                    claim_date=claim.claim_date,
                    amount=claim.amount,
                    description=claim.description,
                )
            )


        history.sort(
            key=lambda item:
                item.start_date
                if item.type == "POLICY"
                else item.claim_date
        )

        return history