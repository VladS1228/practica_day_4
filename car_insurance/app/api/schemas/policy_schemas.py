from datetime import date
import re
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, field_validator, model_validator

from app.exceptions.policy_exceptions import PolicyValidationError


_PROVIDER_PATTERN = re.compile(r"^(?=.{1,255}$)[A-Za-z0-9]+(?: [A-Za-z0-9]+)*$")


class PolicyCreate(BaseModel):
    id: UUID
    car_id: UUID
    provider: str
    start_date: date
    end_date: date
    paid_amount: Decimal
    status: str

    @field_validator("provider")
    @classmethod
    def validate_provider(cls, provider: str) -> str:
        provider = provider.strip()

        if not _PROVIDER_PATTERN.fullmatch(provider):
            raise PolicyValidationError(
                "Provider must contain only letters, numbers and single spaces "
                "and must be at most 255 characters"
            )

        return provider

    @field_validator("paid_amount")
    @classmethod
    def validate_paid_amount(cls, amount: Decimal) -> Decimal:
        if amount <= 0:
            raise PolicyValidationError(
                "Paid amount must be greater than 0"
            )

        return amount

    @model_validator(mode="after")
    def validate_dates(self) -> "PolicyCreate":
        if self.end_date < self.start_date:
            raise PolicyValidationError(
                "End date must be the same as or after start date"
            )

        return self


class PolicyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    provider: str
    start_date: date
    end_date: date
    paid_amount: Decimal
    car_id: UUID
    status: str