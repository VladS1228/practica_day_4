from datetime import date
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class CarHistoryResponse(BaseModel):
    type: str

    policy_id: UUID | None = None
    claim_id: UUID | None = None

    start_date: date | None = None
    end_date: date | None = None
    provider: str | None = None
    paid_amount: Decimal | None = None
    status: str | None = None

    claim_date: date | None = None
    amount: Decimal | None = None
    description: str | None = None