from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.core.dependencies import get_api_key, get_current_db
from app.services.building_service import BuildingService
from app.schemas.building import BuildingCreate, BuildingResponse, BuildingList

router = APIRouter(prefix="/buildings", tags=["Здания"])


@router.get("/", response_model=BuildingList, summary="Получить список зданий")
async def get_buildings(
    skip: int = Query(0, ge=0, description="Смещение"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить список всех зданий с пагинацией
    """
    service = BuildingService(db)
    buildings = service.get_buildings(skip=skip, limit=limit)
    total = service.repository.count(db)
    
    return BuildingList(buildings=buildings, total=total)


@router.get("/{building_id}", response_model=BuildingResponse, summary="Получить здание по ID")
async def get_building(
    building_id: int,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить информацию о здании по его идентификатору
    """
    service = BuildingService(db)
    building = service.get_building(building_id)
    
    if not building:
        raise HTTPException(status_code=404, detail="Здание не найдено")
    
    return building


@router.post("/", response_model=BuildingResponse, summary="Создать новое здание")
async def create_building(
    building_data: BuildingCreate,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Создать новое здание
    """
    service = BuildingService(db)
    return service.create_building(building_data)


@router.get("/search/radius", response_model=BuildingList, summary="Поиск зданий в радиусе")
async def search_buildings_by_radius(
    latitude: float = Query(..., ge=-90, le=90, description="Широта"),
    longitude: float = Query(..., ge=-180, le=180, description="Долгота"),
    radius_km: float = Query(..., gt=0, description="Радиус в километрах"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит результатов"),
    offset: int = Query(0, ge=0, description="Смещение результатов"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Поиск зданий в заданном радиусе от указанной точки
    """
    service = BuildingService(db)
    buildings = service.search_by_radius(
        latitude=latitude,
        longitude=longitude,
        radius_km=radius_km,
        limit=limit,
        offset=offset
    )
    
    return BuildingList(buildings=buildings, total=len(buildings))


@router.get("/search/rectangle", response_model=BuildingList, summary="Поиск зданий в прямоугольной области")
async def search_buildings_by_rectangle(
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
    Поиск зданий в прямоугольной области
    """
    service = BuildingService(db)
    buildings = service.search_by_rectangle(
        min_lat=min_lat,
        max_lat=max_lat,
        min_lon=min_lon,
        max_lon=max_lon,
        limit=limit,
        offset=offset
    )
    
    return BuildingList(buildings=buildings, total=len(buildings)) 