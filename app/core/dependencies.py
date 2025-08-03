from fastapi import HTTPException, Depends, Header
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.config import settings
from typing import Optional


async def get_api_key(x_api_key: Optional[str] = Header(None)) -> str:
    """Проверка API ключа"""
    if not x_api_key or x_api_key != settings.api_key:
        raise HTTPException(
            status_code=401,
            detail="Неверный или отсутствующий API ключ"
        )
    return x_api_key


def get_current_db(db: Session = Depends(get_db)) -> Session:
    """Получение текущей сессии базы данных"""
    return db 