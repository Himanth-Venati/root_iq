"""API request and response schemas."""
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class PlantCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    species: str | None = Field(default=None, max_length=160)
    location: str | None = Field(default=None, max_length=160)


class PlantRead(PlantCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class TelemetryCreate(BaseModel):
    plant_id: int = Field(gt=0)
    sensor_id: str = Field(min_length=1, max_length=80)
    measurement_type: str = Field(min_length=1, max_length=80)
    value: float
    unit: str = Field(min_length=1, max_length=32)
    quality: str = Field(default="valid", max_length=32)
    observed_at: datetime


class TelemetryRead(TelemetryCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    received_at: datetime
