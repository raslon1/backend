from typing import List, Optional
from sqlalchemy.orm import Session
from app.schemas.activity import ActivityCreate, ActivityResponse
from app.repositories.activity import ActivityRepository


class ActivityService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = ActivityRepository()

    def create_activity(self, activity_data: ActivityCreate) -> ActivityResponse:
        # Проверяем уровень вложенности
        if activity_data.parent_id:
            if not self.repository.can_add_child(self.db, activity_data.parent_id):
                raise ValueError("Превышее лимит уровней вложенности (максимум 3)")
            
            parent = self.repository.get(self.db, activity_data.parent_id)
            if parent:
                activity_data.level = parent.level + 1

        activity_dict = activity_data.model_dump()
        activity = self.repository.create(self.db, obj_in=activity_dict)
        return ActivityResponse.model_validate(activity)

    def get_activity(self, activity_id: int) -> Optional[ActivityResponse]:
        """Получить деятельность по ID"""
        activity = self.repository.get(self.db, activity_id)
        if not activity:
            return None
        return ActivityResponse.model_validate(activity)

    def get_activities(self, skip: int = 0, limit: int = 100) -> List[ActivityResponse]:
        activities = self.repository.get_multi(self.db, skip=skip, limit=limit)
        return [ActivityResponse.model_validate(activity) for activity in activities]

    def get_root_activities(self) -> List[ActivityResponse]:
        """Получить корневые деятельности"""
        activities = self.repository.get_root_activities(self.db)
        return [ActivityResponse.model_validate(activity) for activity in activities]

    def get_children(self, parent_id: int) -> List[ActivityResponse]:
        """Получить дочерние деятельности"""
        activities = self.repository.get_children(self.db, parent_id)
        return [ActivityResponse.model_validate(activity) for activity in activities]

    def get_activity_tree(self, activity_id: int) -> List[ActivityResponse]:
        """Получить дерево деятельности"""
        activities = self.repository.get_activity_tree(self.db, activity_id)
        return [ActivityResponse.model_validate(activity) for activity in activities]

    def search_by_name(self, name: str, limit: int = 100) -> List[ActivityResponse]:
        """Поиск деятельности по названию"""
        activities = self.repository.search_by_name(self.db, name, limit)
        return [ActivityResponse.model_validate(activity) for activity in activities]

    def get_activities_by_level(self, level: int) -> List[ActivityResponse]:
        """Получить деятельности по уровню"""
        activities = self.repository.get_activities_by_level(self.db, level)
        return [ActivityResponse.model_validate(activity) for activity in activities] 