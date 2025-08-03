from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.building import Building
from .base import BaseRepository


class BuildingRepository(BaseRepository[Building]):
    def __init__(self):
        super().__init__(Building)

    def get_by_address(self, db: Session, address: str) -> Optional[Building]:
        return db.query(Building).filter(Building.address == address).first()

    def search_by_radius(
        self, 
        db: Session, 
        latitude: float, 
        longitude: float, 
        radius_km: float,
        limit: int = 100,
        offset: int = 0
    ) -> List[Building]:
        """
        Поиск зданий в заданном радиусе от указанной точки
        Использует формулу гаверсинуса для расчета расстояния
        """
        # Формула гаверсинуса для расчета расстояния между двумя точками на сфере
        distance_formula = func.acos(
            func.sin(func.radians(latitude)) * func.sin(func.radians(Building.latitude)) +
            func.cos(func.radians(latitude)) * func.cos(func.radians(Building.latitude)) *
            func.cos(func.radians(longitude) - func.radians(Building.longitude))
        ) * 6371  # Радиус Земли в километрах

        return (
            db.query(Building)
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
    ) -> List[Building]:
        """
        Поиск зданий в прямоугольной области
        """
        return (
            db.query(Building)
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