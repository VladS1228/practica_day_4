from app.db.models import Policy
from typing import Protocol

class PolicyRepository(Protocol):
    def create_policy(self, policy: Policy) -> Policy: ...