from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func, or_, and_
from app.models.organization import Organization
from app.models.building import Building
from app.models.activity import Activity
from .base import BaseRepository
from .activity import ActivityRepository


class OrganizationRepository(BaseRepository[Organization]):
    def __init__(self):
        super().__init__(Organization)

    def get_by_name(self, db: Session, name: str) -> List[Organization]:
        """Поисек организаций по названию"""
        return (
            db.query(Organization)
            .filter(Organization.name.ilike(f"%{name}%"))
            .all()
        )

    def get_by_building(self, db: Session, building_id: int) -> List[Organization]:
        """Получить все организации в конкретном здании"""
        return (
            db.query(Organization)
            .filter(Organization.building_id == building_id)
            .all()
        )

    def get_by_activity(self, db: Session, activity_id: int) -> List[Organization]:
        """Получить все организации по виду деятельности"""
        return (
            db.query(Organization)
            .join(Organization.activities)
            .filter(Activity.id == activity_id)
            .all()
        )

    def get_by_activity_tree(self, db: Session, activity_id: int) -> List[Organization]:
        """Получить организации по дереву деятельности (включая дочерние)"""
        # Получаем все дочерние деятельности
        activity_repo = ActivityRepository()
        activity_tree = activity_repo.get_activity_tree(db, activity_id)
        activity_ids = [activity.id for activity in activity_tree]
        
        return (
            db.query(Organization)
            .join(Organization.activities)
            .filter(Activity.id.in_(activity_ids))
            .distinct()
            .all()
        )

    def search_by_radius(
        self,
        db: Session,
        latitude: float,
        longitude: float,
        radius_km: float,
        limit: int = 100,
        offset: int = 0
    ) -> List[Organization]:
        """Поиск организаций в заданном радиусе"""
        # Формула гаверсинуса для расчета расстояния
        distance_formula = func.acos(
            func.sin(func.radians(latitude)) * func.sin(func.radians(Building.latitude)) +
            func.cos(func.radians(latitude)) * func.cos(func.radians(Building.latitude)) *
            func.cos(func.radians(longitude) - func.radians(Building.longitude))
        ) * 6371 # Радиус Земли в километрах 6371

        return (
            db.query(Organization)
            .join(Organization.building)
            .filter(distance_formula <= radius_km)
            .order_by(distance_formula)
            .offset(offset)
            .limit(limit)
            .all()
        )

    def search_by_rectangle(
        self,
        db: Session,
        min_lat: float,
        max_lat: float,
        min_lon: float,
        max_lon: float,
        limit: int = 100,
        offset: int = 0
    ) -> List[Organization]:
        """Поиск организаций в прямоугольной области"""
        return (
            db.query(Organization)
            .join(Organization.building)
            .filter(
                Building.latitude >= min_lat,
                Building.latitude <= max_lat,
                Building.longitude >= min_lon,
                Building.longitude <= max_lon
            )
            .offset(offset)
            .limit(limit)
            .all()
        )

    def search_organizations(
        self,
        db: Session,
        name: Optional[str] = None,
        activity_id: Optional[int] = None,
        building_id: Optional[int] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        radius_km: Optional[float] = None,
        limit: int = 100,
        offset: int = 0
    ) -> List[Organization]:
        """Комплексный поиск организаций"""
        query = db.query(Organization)

        if name:
            query = query.filter(Organization.name.ilike(f"%{name}%"))

        if building_id:
            query = query.filter(Organization.building_id == building_id)

        if activity_id:
            query = query.join(Organization.activities).filter(Activity.id == activity_id)

        if latitude and longitude and radius_km:
            query = query.join(Organization.building)
            distance_formula = func.acos(
                func.sin(func.radians(latitude)) * func.sin(func.radians(Building.latitude)) +
                func.cos(func.radians(latitude)) * func.cos(func.radians(Building.latitude)) *
                func.cos(func.radians(longitude) - func.radians(Building.longitude))
            ) * 6371
            query = query.filter(distance_formula <= radius_km)

        return query.offset(offset).limit(limit).all() 