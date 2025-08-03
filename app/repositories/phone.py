from typing import List
from sqlalchemy.orm import Session
from app.models.phone import Phone
from .base import BaseRepository


class PhoneRepository(BaseRepository[Phone]):
    def __init__(self):
        super().__init__(Phone)

    def get_by_organization(self, db: Session, organization_id: int) -> List[Phone]:
        """Получить все телефоны организации"""
        return (
            db.query(Phone)
            .filter(Phone.organization_id == organization_id)
            .all()
        )

    def get_by_number(self, db: Session, number: str) -> Phone:
        """Получить телефон по номеру"""
        return db.query(Phone).filter(Phone.number == number).first() 