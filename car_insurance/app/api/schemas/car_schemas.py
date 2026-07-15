from uuid import UUID

import re

from pydantic import BaseModel, ConfigDict, Field

from app.api.schemas.owner_schemas import OwnerResponse
from app.utils.enums.car_category import CarCategory
from pydantic import BaseModel, ConfigDict, Field, field_validator
from app.exceptions.car_exceptions import CarValidationError

VIN_PATTERN = re.compile(r"^[A-Za-z0-9]{17}$")
_NAME_PATTERN = re.compile(r"^(?=.{1,150}$)[A-Za-z0-9]+(?: [A-Za-z0-9]+)*$")

class CarResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: UUID
    vin: str
    make: str
    model: str
    year_of_manufacture: int = Field(alias="yearOfManufacture")
    power: int
    cc: int
    category: str
    owner: OwnerResponse

class CarCreate(BaseModel):
    vin: str
    make: str | None = None
    model: str | None = None
    year_of_manufacture: int
    category: CarCategory | None = None
    cc: int
    power: int
    owner_id: UUID

    @field_validator("vin")
    @classmethod
    def validate_vin(cls, value: str) -> str:
        value = value.strip()

        if not _VIN_PATTERN.fullmatch(value):
            raise CarValidationError(
                "VIN must contain exactly 17 alphanumeric characters"
            )

        return value

    @field_validator("make")
    @classmethod
    def validate_make(cls, value: str | None) -> str | None:
        if value is None:
            return value

        value = value.strip()

        if not _NAME_PATTERN.fullmatch(value):
            raise CarValidationError(
                "Make must contain only letters, numbers and single spaces "
                "and be at most 150 characters"
            )

        return value

    @field_validator("model")
    @classmethod
    def validate_model(cls, value: str | None) -> str | None:
        if value is None:
            return value

        value = value.strip()

        if not _NAME_PATTERN.fullmatch(value):
            raise CarValidationError(
                "Model must contain only letters, numbers and single spaces "
                "and be at most 150 characters"
            )

        return value

    @field_validator("cc")
    @classmethod
    def validate_cc(cls, value: int) -> int:
        if value <= 0 or value > 10000:
            raise CarValidationError(
                "CC must be between 1 and 10000"
            )

        return value

    @field_validator("power")
    @classmethod
    def validate_power(cls, value: int) -> int:
        if value <= 0 or value > 500:
            raise CarValidationError(
                "Power must be between 1 and 500"
            )

        return value