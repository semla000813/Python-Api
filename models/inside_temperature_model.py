from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field, field_validator, AwareDatetime


class InsideTemperatureModel(BaseModel):
    deviceId: str
    type: Literal["temperature"]
    location: Literal["inside"]
    value: float = Field(ge=0, allow_inf_nan=False, strict=True)
    unit: Literal["°C"]
    timestamp: AwareDatetime

    @field_validator("deviceId")
    @classmethod
    def validate_device_id(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("DeviceId must not be empty.")
        return value


    @field_validator("timestamp", mode="before")
    @classmethod
    def validate_timestamp(cls, value):
        if not isinstance(value, str):
            raise ValueError("Timestamp must be a valid datetime string.")

        try:
            return datetime.fromisoformat(value)
        except ValueError:
            raise ValueError("Timestamp has an invalid format.") 

        