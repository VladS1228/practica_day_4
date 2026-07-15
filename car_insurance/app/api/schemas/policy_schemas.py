from datetime import date
import re
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, field_validator, model_validator

from app.exceptions.policy_exceptions import PolicyValidationError
from app.utils.date_validator import DateValidator

_PROVIDER_PATTERN = re.compile(
    r"^(?=.{1,150}$)[A-Za-z0-9]+(?: [A-Za-z0-9]+)*$"
)
class InsuranceValidityResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    car_id: UUID
    date: date
    valid: bool

class PolicyCreate(BaseModel):
    provider: str
    start_date: date
    end_date: date
    paid_amount: Decimal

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
        if amount > 1000000:
            raise PolicyValidationError(
                "Paid amount must be at most 1000000"
    )
        return amount

    @model_validator(mode="after")
    def validate_dates(self) -> "PolicyCreate":

        DateValidator.ensure_date_year_between(
            self.start_date,
            DateValidator.MIN_YEAR,
            DateValidator.MAX_POLICY_YEAR,
            PolicyValidationError(
                "Start date year must be between 1900 and 2100"
            ),
        )

        DateValidator.ensure_date_year_between(
            self.end_date,
            DateValidator.MIN_YEAR,
            DateValidator.MAX_POLICY_YEAR,
            PolicyValidationError(
                "End date year must be between 1900 and 2100"
            ),
        )

        DateValidator.ensure_end_date_not_before_start_date(
            self.start_date,
            self.end_date,
            PolicyValidationError(
                "End date must be the same as or after start date"
            ),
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
    status: str | None = None

class InsuranceValidityQuery(BaseModel):
    date: date

    @field_validator("date")
    @classmethod
    def validate_date(cls, value: date) -> date:
        DateValidator.ensure_date_year_between(
            value,
            DateValidator.MIN_YEAR,
            DateValidator.MAX_POLICY_YEAR,
            PolicyValidationError(
                "Date year must be between 1900 and 2100"
            ),
        )

        return value