from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session
from app.core.dependencies import get_api_key, get_current_db
from app.services.activity_service import ActivityService
from app.schemas.activity import ActivityCreate, ActivityResponse, ActivityList

router = APIRouter(prefix="/activities", tags=["Деятельность"])


@router.get("/", response_model=ActivityList, summary="Получить список деятельностей")
async def get_activities(
    skip: int = Query(0, ge=0, description="Смещение"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить список всех деятельностей с пагинацией
    """
    service = ActivityService(db)
    activities = service.get_activities(skip=skip, limit=limit)
    total = service.repository.count(db)
    
    return ActivityList(activities=activities, total=total)


@router.get("/{activity_id}", response_model=ActivityResponse, summary="Получить деятельность по ID")
async def get_activity(
    activity_id: int,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить информацию о деятельности по её идентификатору
    """
    service = ActivityService(db)
    activity = service.get_activity(activity_id)
    
    if not activity:
        raise HTTPException(status_code=404, detail="Деятельность не найдена")
    
    return activity


@router.post("/", response_model=ActivityResponse, summary="Создать новую деятельность")
async def create_activity(
    activity_data: ActivityCreate,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Создать новую деятельность
    """
    service = ActivityService(db)
    try:
        return service.create_activity(activity_data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/root/list", response_model=ActivityList, summary="Получить корневые деятельности")
async def get_root_activities(
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить все корневые деятельности (уровень 1)
    """
    service = ActivityService(db)
    activities = service.get_root_activities()
    
    return ActivityList(activities=activities, total=len(activities))


@router.get("/{activity_id}/children", response_model=ActivityList, summary="Получить дочерние деятельности")
async def get_activity_children(
    activity_id: int,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить дочерние деятельности для указанной деятельности
    """
    service = ActivityService(db)
    activities = service.get_children(activity_id)
    
    return ActivityList(activities=activities, total=len(activities))


@router.get("/{activity_id}/tree", response_model=ActivityList, summary="Получить дерево деятельности")
async def get_activity_tree(
    activity_id: int,
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить дерево деятельности начиная с указанной деятельности
    """
    service = ActivityService(db)
    activities = service.get_activity_tree(activity_id)
    
    return ActivityList(activities=activities, total=len(activities))


@router.get("/search/name", response_model=ActivityList, summary="Поиск деятельности по названию")
async def search_activities_by_name(
    name: str = Query(..., description="Название для поиска"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит результатов"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Поиск деятельности по названию
    """
    service = ActivityService(db)
    activities = service.search_by_name(name, limit)
    
    return ActivityList(activities=activities, total=len(activities))


@router.get("/level/{level}", response_model=ActivityList, summary="Получить деятельности по уровню")
async def get_activities_by_level(
    level: int = Path(..., ge=1, le=3, description="Уровень деятельности"),
    db: Session = Depends(get_current_db),
    api_key: str = Depends(get_api_key)
):
    """
    Получить все деятельности определенного уровня
    """
    service = ActivityService(db)
    activities = service.get_activities_by_level(level)
    
    return ActivityList(activities=activities, total=len(activities)) 