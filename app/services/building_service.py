from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.building import Building
from app.schemas.building import BuildingCreate, BuildingResponse
from app.repositories.building import BuildingRepository


class BuildingService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = BuildingRepository()

    def create_building(self, building_data: BuildingCreate) -> BuildingResponse:
        building_dict = building_data.model_dump()
        building = self.repository.create(self.db, obj_in=building_dict)
        return BuildingResponse.model_validate(building)

    def get_building(self, building_id: int) -> Optional[BuildingResponse]:
        building = self.repository.get(self.db, building_id)
        if not building:
            return None
        return BuildingResponse.model_validate(building)

    def get_buildings(self, skip: int = 0, limit: int = 100) -> List[BuildingResponse]:
        buildings = self.repository.get_multi(self.db, skip=skip, limit=limit)
        return [BuildingResponse.model_validate(building) for building in buildings]

    def search_by_radius(
        self, 
        latitude: float, 
        longitude: float, 
        radius_km: float,
        limit: int = 100,
        offset: int = 0
    ) -> List[BuildingResponse]:
        buildings = self.repository.search_by_radius(
            self.db, latitude, longitude, radius_km, limit, offset
        )
        return [BuildingResponse.model_validate(building) for building in buildings]

    def search_by_rectangle(
        self,
        min_lat: float,
        max_lat: float,
        min_lon: float,
        max_lon: float,
        limit: int = 100,
        offset: int = 0
    ) -> List[BuildingResponse]:
        buildings = self.repository.search_by_rectangle(
            self.db, min_lat, max_lat, min_lon, max_lon, limit, offset
        )
        return [BuildingResponse.model_validate(building) for building in buildings]

    def get_building_by_address(self, address: str) -> Optional[BuildingResponse]:
        building = self.repository.get_by_address(self.db, address)
        if not building:
            return None
        return BuildingResponse.model_validate(building) 