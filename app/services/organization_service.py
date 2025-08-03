from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.activity import Activity
from app.schemas.organization import OrganizationCreate, OrganizationResponse, OrganizationSearchParams
from app.repositories.organization import OrganizationRepository
from app.repositories.phone import PhoneRepository


class OrganizationService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = OrganizationRepository()
        self.phone_repository = PhoneRepository()

    def create_organization(self, organization_data: OrganizationCreate) -> OrganizationResponse:
        # Создаем организацию
        org_dict = {
            "name": organization_data.name,
            "building_id": organization_data.building_id
        }
        organization = self.repository.create(self.db, obj_in=org_dict)
        
        # Добавляем телефоны
        for phone_number in organization_data.phone_numbers:
            phone_dict = {
                "number": phone_number,
                "organization_id": organization.id
            }
            self.phone_repository.create(self.db, obj_in=phone_dict)
        
        # Добавляем связи с деятельностью
        if organization_data.activity_ids:
            activities = self.db.query(Activity).filter(Activity.id.in_(organization_data.activity_ids)).all()
            organization.activities = activities
            self.db.commit()
        
        # Обновляем объект для получения связанных данных
        self.db.refresh(organization)
        return OrganizationResponse.model_validate(organization)

    def get_organization(self, organization_id: int) -> Optional[OrganizationResponse]:
        organization = self.repository.get(self.db, organization_id)
        if not organization:
            return None
        return OrganizationResponse.model_validate(organization)

    def get_organizations(self, skip: int = 0, limit: int = 100) -> List[OrganizationResponse]:
        organizations = self.repository.get_multi(self.db, skip=skip, limit=limit)
        return [OrganizationResponse.model_validate(org) for org in organizations]

    def get_organizations_by_building(self, building_id: int) -> List[OrganizationResponse]:
        organizations = self.repository.get_by_building(self.db, building_id)
        return [OrganizationResponse.model_validate(org) for org in organizations]

    def get_organizations_by_activity(self, activity_id: int) -> List[OrganizationResponse]:
        organizations = self.repository.get_by_activity(self.db, activity_id)
        return [OrganizationResponse.model_validate(org) for org in organizations]

    def get_organizations_by_activity_tree(self, activity_id: int) -> List[OrganizationResponse]:
        organizations = self.repository.get_by_activity_tree(self.db, activity_id)
        return [OrganizationResponse.model_validate(org) for org in organizations]

    def search_organizations_by_name(self, name: str) -> List[OrganizationResponse]:
        organizations = self.repository.get_by_name(self.db, name)
        return [OrganizationResponse.model_validate(org) for org in organizations]

    def search_organizations_by_radius(
        self,
        latitude: float,
        longitude: float,
        radius_km: float,
        limit: int = 100,
        offset: int = 0
    ) -> List[OrganizationResponse]:
        organizations = self.repository.search_by_radius(
            self.db, latitude, longitude, radius_km, limit, offset
        )
        return [OrganizationResponse.model_validate(org) for org in organizations]

    def search_organizations_by_rectangle(
        self,
        min_lat: float,
        max_lat: float,
        min_lon: float,
        max_lon: float,
        limit: int = 100,
        offset: int = 0
    ) -> List[OrganizationResponse]:
        organizations = self.repository.search_by_rectangle(
            self.db, min_lat, max_lat, min_lon, max_lon, limit, offset
        )
        return [OrganizationResponse.model_validate(org) for org in organizations]

    def search_organizations(self, params: OrganizationSearchParams) -> List[OrganizationResponse]:
        organizations = self.repository.search_organizations(
            self.db,
            name=params.name,
            activity_id=params.activity_id,
            building_id=params.building_id,
            latitude=params.latitude,
            longitude=params.longitude,
            radius_km=params.radius_km,
            limit=params.limit,
            offset=params.offset
        )
        return [OrganizationResponse.model_validate(org) for org in organizations] 