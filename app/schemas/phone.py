from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class PhoneBase(BaseModel):
    number: str = Field(..., description="Номер телефона")


class PhoneCreate(PhoneBase):
    organization_id: int = Field(..., description="ID организациии")


class PhoneResponse(PhoneBase):
    id: int
    organization_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True 