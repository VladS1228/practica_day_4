from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.api.schemas.owner_schemas import OwnerResponse

class CarResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    vin: str
    make: str
    model: str
    yearOfManufacture: int
    power: int
    cc: int
    category: str
    owner: OwnerResponse