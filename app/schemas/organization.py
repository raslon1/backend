from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from .building import BuildingResponse
from .activity import ActivityResponse
from .phone import PhoneResponse


class OrganizationBase(BaseModel):
    name: str = Field(..., description="Название организации")
    building_id: int = Field(..., description="ID здания")


class OrganizationCreate(OrganizationBase):
    phone_numbers: List[str] = Field(..., description="Список номеров телефонов")
    activity_ids: List[int] = Field(..., description="Список ID видов деятельности")


class OrganizationResponse(OrganizationBase):
    id: int
    building: BuildingResponse
    phones: List[PhoneResponse]
    activities: List[ActivityResponse]
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class OrganizationList(BaseModel):
    organizations: List[OrganizationResponse]
    total: int


class OrganizationSearchParams(BaseModel):
    name: Optional[str] = Field(None, description="Поиск по названию")
    activity_id: Optional[int] = Field(None, description="Поиск по виду деятельности")
    building_id: Optional[int] = Field(None, description="Поиск по зданию")
    latitude: Optional[float] = Field(None, ge=-90, le=90, description="Широта для поиска по радиусу")
    longitude: Optional[float] = Field(None, ge=-180, le=180, description="Долгота для поиска по радиусу")
    radius_km: Optional[float] = Field(None, gt=0, description="Радиус поиска в километрах")
    limit: Optional[int] = Field(100, ge=1, le=1000, description="Лимит результатов")
    offset: Optional[int] = Field(0, ge=0, description="Смещение результатов") 