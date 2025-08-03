from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from app.models.activity import Activity
from .base import BaseRepository


class ActivityRepository(BaseRepository[Activity]):
    def __init__(self):
        super().__init__(Activity)

    def get_by_name(self, db: Session, name: str) -> Optional[Activity]:
        return db.query(Activity).filter(Activity.name == name).first()

    def get_root_activities(self, db: Session) -> List[Activity]:
        """Получить все корневые деятельности (уровень 1)"""
        return db.query(Activity).filter(Activity.level == 1).all()

    def get_children(self, db: Session, parent_id: int) -> List[Activity]:
        """Получить дочерние деятельности"""
        return db.query(Activity).filter(Activity.parent_id == parent_id).all()

    def get_all_children_recursive(self, db: Session, activity_id: int) -> List[Activity]:
        """Получить все дочерние деятельности рекурсивно"""
        activity = self.get(db, activity_id)
        if not activity:
            return []
        
        children = self.get_children(db, activity_id)
        all_children = children.copy()
        
        for child in children:
            all_children.extend(self.get_all_children_recursive(db, child.id))
        
        return all_children

    def get_activity_tree(self, db: Session, activity_id: int) -> List[Activity]:
        """Получить дерево деятельности начиная с указанной деятельности"""
        activity = self.get(db, activity_id)
        if not activity:
            return []
        
        # Получаем все дочерние деятельности
        children = self.get_all_children_recursive(db, activity_id)
        return [activity] + children

    def search_by_name(self, db: Session, name: str, limit: int = 100) -> List[Activity]:
        """Поиск деятельности по названию"""
        return (
            db.query(Activity)
            .filter(Activity.name.ilike(f"%{name}%"))
            .limit(limit)
            .all()
        )

    def get_activities_by_level(self, db: Session, level: int) -> List[Activity]:
        """Получить все деятельности определенного уровня"""
        return db.query(Activity).filter(Activity.level == level).all()

    def can_add_child(self, db: Session, parent_id: int) -> bool:
        """Проверить, можно ли добавить дочернюю деятельность (не превышен лимит уровней)"""
        parent = self.get(db, parent_id)
        if not parent:
            return False
        return parent.level < 3 