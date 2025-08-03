from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.core.dependencies import get_api_key, get_current_db
from app.services.organization_service import OrganizationService
from app.schemas.organization import (
    OrganizationCreate, 
    OrganizationResponse, 
    OrganizationList,
    OrganizationSearchParams
)

router = APIRouter(prefix="/organizations", tags=["Организации"])


@router.get("/", response_model=OrganizationList, summary="Получить список организаций")
async def get_organizations(
    skip: int = Query(0, ge=0, description="Смещение"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить список всех организаций с пагинацией
    """
    service = OrganizationService(db)
    organizations = service.get_organizations(skip=skip, limit=limit)
    total = service.repository.count(db)
    
    return OrganizationList(organizations=organizations, total=total)


@router.get("/{organization_id}", response_model=OrganizationResponse, summary="Получить организацию по ID")
async def get_organization(
    organization_id: int,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить информацию об организации по её идентификатору
    """
    service = OrganizationService(db)
    organization = service.get_organization(organization_id)
    
    if not organization:
        raise HTTPException(status_code=404, detail="Организация не найдена")
    
    return organization


@router.post("/", response_model=OrganizationResponse, summary="Создать новую организацию")
async def create_organization(
    organization_data: OrganizationCreate,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Создать новкю организацию
    """
    service = OrganizationService(db)
    return service.create_organization(organization_data)


@router.get("/building/{building_id}", response_model=OrganizationList, summary="Организации в здании")
async def get_organizations_by_building(
    building_id: int,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить список всех организаций, находящихся в конкретном здании
    """
    service = OrganizationService(db)
    organizations = service.get_organizations_by_building(building_id)
    
    return OrganizationList(organizations=organizations, total=len(organizations))


@router.get("/activity/{activity_id}", response_model=OrganizationList, summary="Организации по деятельности")
async def get_organizations_by_activity(
    activity_id: int,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить список всех организаций, которые относятся к указанному виду деятельности
    """
    service = OrganizationService(db)
    organizations = service.get_organizations_by_activity(activity_id)
    
    return OrganizationList(organizations=organizations, total=len(organizations))


@router.get("/activity/{activity_id}/tree", response_model=OrganizationList, summary="Организации по дереву деятельности")
async def get_organizations_by_activity_tree(
    activity_id: int,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить организации по дереву деятельности (включая дочерние)
    """
    service = OrganizationService(db)
    organizations = service.get_organizations_by_activity_tree(activity_id)
    
    return OrganizationList(organizations=organizations, total=len(organizations))


@router.get("/search/name", response_model=OrganizationList, summary="Поиск организаций по названию")
async def search_organizations_by_name(
    name: str = Query(..., description="Название для поиска"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Поиск организаций по названию
    """
    service = OrganizationService(db)
    organizations = service.search_organizations_by_name(name)
    
    return OrganizationList(organizations=organizations, total=len(organizations))


@router.get("/search/radius", response_model=OrganizationList, summary="Поиск организаций в радиусе")
async def search_organizations_by_radius(
    latitude: float = Query(..., ge=-90, le=90, description="Широта"),
    longitude: float = Query(..., ge=-180, le=180, description="Долгота"),
    radius_km: float = Query(..., gt=0, description="Радиус в километрах"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит результатов"),
    offset: int = Query(0, ge=0, description="Смещение результатов"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Поиск организаций в заданном радиусе от указанной точки
    """
    service = OrganizationService(db)
    organizations = service.search_organizations_by_radius(
        latitude=latitude,
        longitude=longitude,
        radius_km=radius_km,
        limit=limit,
        offset=offset
    )
    
    return OrganizationList(organizations=organizations, total=len(organizations))


@router.get("/search/rectangle", response_model=OrganizationList, summary="Поиск организаций в прямоугольной области")
async def search_organizations_by_rectangle(
    min_lat: float = Query(..., ge=-90, le=90, description="Минимальная широта"),
    max_lat: float = Query(..., ge=-90, le=90, description="Максимальная широта"),
    min_lon: float = Query(..., ge=-180, le=180, description="Минимальная долгота"),
    max_lon: float = Query(..., ge=-180, le=180, description="Максимальная долгота"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит результатов"),
    offset: int = Query(0, ge=0, description="Смещение результатов"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Поиск организаций в прямоугольной области
    """
    service = OrganizationService(db)
    organizations = service.search_organizations_by_rectangle(
        min_lat=min_lat,
        max_lat=max_lat,
        min_lon=min_lon,
        max_lon=max_lon,
        limit=limit,
        offset=offset
    )
    
    return OrganizationList(organizations=organizations, total=len(organizations))


@router.get("/search/complex", response_model=OrganizationList, summary="Комплексный поиск организаций")
async def search_organizations_complex(
    name: Optional[str] = Query(None, description="Поиск по названию"),
    activity_id: Optional[int] = Query(None, description="Поиск по виду деятельности"),
    building_id: Optional[int] = Query(None, description="Поиск по зданию"),
    latitude: Optional[float] = Query(None, ge=-90, le=90, description="Широта для поиска по радиусу"),
    longitude: Optional[float] = Query(None, ge=-180, le=180, description="Долгота для поиска по радиусу"),
    radius_km: Optional[float] = Query(None, gt=0, description="Радиус поиска в километрах"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит результатов"),
    offset: int = Query(0, ge=0, description="Смещение результатов"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Комплексный поиск организаций по различным критериям
    """
    params = OrganizationSearchParams(
        name=name,
        activity_id=activity_id,
        building_id=building_id,
        latitude=latitude,
        longitude=longitude,
        radius_km=radius_km,
        limit=limit,
        offset=offset
    )
    
    service = OrganizationService(db)
    organizations = service.search_organizations(params)
    
    return OrganizationList(organizations=organizations, total=len(organizations)) 