from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class ActivityBase(BaseModel):
    name: str = Field(..., description="Название деятельности")
    parent_id: Optional[int] = Field(None, description="ID родительской деятельности")
    level: int = Field(..., ge=1, le=3, description="Уровень в иерархии (1-3)")


class ActivityCreate(ActivityBase):
    pass


class ActivityResponse(ActivityBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    children: List['ActivityResponse'] = []

    class Config:
        from_attributes = True


# Для избежания циклических импортов
ActivityResponse.model_rebuild()


class ActivityList(BaseModel):
    activities: List[ActivityResponse]
    total: int 