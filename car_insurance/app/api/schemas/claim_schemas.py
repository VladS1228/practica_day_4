from datetime import date
from decimal import Decimal
from uuid import UUID

from app.utils.date_validator import DateValidator
from pydantic import BaseModel, ConfigDict, field_validator

from app.exceptions.claim_exceptions import ClaimValidationError


class ClaimCreate(BaseModel):
    claim_date: date
    description: str
    amount: Decimal

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str):
        value = value.strip()

        if not value:
            raise ClaimValidationError(
                "Description cannot be empty"
            )

        return value


    @field_validator("amount")
    @classmethod
    def validate_amount(cls, value: Decimal):
        if value <= 0:
            raise ClaimValidationError(
                "Amount must be greater than 0"
            )

        if value >= 1000000:
            raise ClaimValidationError(
                "Amount must be less than 1000000"
            )

        return value

    @field_validator("claim_date")
    @classmethod
    def validate_claim_date(cls, value: date) -> date:
        return DateValidator.ensure_date_year_between(
            value,
            DateValidator.MIN_YEAR,
            DateValidator.MAX_POLICY_YEAR,
            ClaimValidationError(
                "Claim date year must be between 1900 and 2100"
            ),
        )


class ClaimResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    car_id: UUID
    claim_date: date
    description: str
    amount: Decimal