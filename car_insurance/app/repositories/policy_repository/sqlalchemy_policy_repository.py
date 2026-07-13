from sqlalchemy.orm import Session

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