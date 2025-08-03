#!/usr/bin/env python3
"""
Скрипт для заполнения базы данных тестовыми данными
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal, engine, Base
from app.models.building import Building
from app.models.activity import Activity
from app.models.organization import Organization
from app.models.phone import Phone



def create_tables():
    """Создание таблиц"""
    Base.metadata.create_all(bind=engine)


def seed_data():
    """Заполнение базы данных тестовыми данными"""
    db = SessionLocal()
    
    try:
        # Проверяем, есть ли уже данные
        if db.query(Building).count() > 0:
            print("База данных уже содержит данные. Пропускаем заполнение.")
            return
        
        print("Создание тестовых данных...")
        
        # Создание зданий
        buildings = [
            Building(
                address="г. Москва, ул. Ленина, 1, офис 3",
                latitude=55.7558,
                longitude=37.6176
            ),
            Building(
                address="г. Москва, ул. Тверская, 15",
                latitude=55.7575,
                longitude=37.6133
            ),
            Building(
                address="г. Москва, ул. Арбат, 25",
                latitude=55.7494,
                longitude=37.5914
            ),
            Building(
                address="г. Москва, ул. Блюхера, 32/1",
                latitude=55.7600,
                longitude=37.6400
            ),
            Building(
                address="г. Москва, ул. Новый Арбат, 10",
                latitude=55.7500,
                longitude=37.5800
            )
        ]
        
        for building in buildings:
            db.add(building)
        db.commit()
        
        # Создание деятельности (иерархическая структура)
        activities = [
            # Уровень 1
            Activity(name="Еда", level=1),
            Activity(name="Автомобили", level=1),
            Activity(name="Услуги", level=1),
            
            # Уровень 2 - Еда
            Activity(name="Мясная продукция", level=2, parent_id=1),
            Activity(name="Молочная продукция", level=2, parent_id=1),
            Activity(name="Хлебобулочные изделия", level=2, parent_id=1),
            
            # Уровень 2 - Автомобили
            Activity(name="Грузовые", level=2, parent_id=2),
            Activity(name="Легковые", level=2, parent_id=2),
            
            # Уровень 3 - Автомобили
            Activity(name="Запчасти", level=3, parent_id=8),
            Activity(name="Аксессуары", level=3, parent_id=8),
            
            # Уровень 2 - Услуги
            Activity(name="Ремонт", level=2, parent_id=3),
            Activity(name="Консультации", level=2, parent_id=3),
        ]
        
        for activity in activities:
            db.add(activity)
        db.commit()
        
        # Создание организаций
        organizations = [
            Organization(
                name='ООО "Рога и Копыта"',
                building_id=1
            ),
            Organization(
                name='ИП "Молочная ферма"',
                building_id=2
            ),
            Organization(
                name='ООО "АвтоСервис"',
                building_id=3
            ),
            Organization(
                name='ООО "МясКомбинат"',
                building_id=4
            ),
            Organization(
                name='ИП "ХлебПром"',
                building_id=5
            ),
            Organization(
                name='ООО "АвтоЗапчасти"',
                building_id=1
            ),
            Organization(
                name='ООО "КонсультантПлюс"',
                building_id=2
            ),
        ]
        
        for org in organizations:
            db.add(org)
        db.commit()
        
        # Добавление телефонов
        phones = [
            Phone(number="2-222-222", organization_id=1),
            Phone(number="3-333-333", organization_id=1),
            Phone(number="8-923-666-13-13", organization_id=1),
            Phone(number="4-444-444", organization_id=2),
            Phone(number="5-555-555", organization_id=3),
            Phone(number="6-666-666", organization_id=4),
            Phone(number="7-777-777", organization_id=5),
            Phone(number="8-888-888", organization_id=6),
            Phone(number="9-999-999", organization_id=7),
        ]
        
        for phone in phones:
            db.add(phone)
        db.commit()
        
        # Связывание организаций с деятельностью
        # ООО "Рога и Копыта" - мясная и молочная продукция
        org1 = db.query(Organization).filter(Organization.name == 'ООО "Рога и Копыта"').first()
        activity1 = db.query(Activity).filter(Activity.name == "Мясная продукция").first()
        activity2 = db.query(Activity).filter(Activity.name == "Молочная продукция").first()
        org1.activities = [activity1, activity2]
        
        # ИП "Молочная ферма" - молочная продукция
        org2 = db.query(Organization).filter(Organization.name == 'ИП "Молочная ферма"').first()
        org2.activities = [activity2]
        
        # ООО "АвтоСервис" - автомобили, легковые, запчасти
        org3 = db.query(Organization).filter(Organization.name == 'ООО "АвтоСервис"').first()
        activity_cars = db.query(Activity).filter(Activity.name == "Легковые").first()
        activity_parts = db.query(Activity).filter(Activity.name == "Запчасти").first()
        org3.activities = [activity_cars, activity_parts]
        
        # ООО "МясКомбинат" - мясная продукция
        org4 = db.query(Organization).filter(Organization.name == 'ООО "МясКомбинат"').first()
        org4.activities = [activity1]
        
        # ИП "ХлебПром" - хлебобулочные изделия
        org5 = db.query(Organization).filter(Organization.name == 'ИП "ХлебПром"').first()
        activity_bread = db.query(Activity).filter(Activity.name == "Хлебобулочные изделия").first()
        org5.activities = [activity_bread]
        
        # ООО "АвтоЗапчасти" - автомобили, легковые, запчасти, аксессуары
        org6 = db.query(Organization).filter(Organization.name == 'ООО "АвтоЗапчасти"').first()
        activity_accessories = db.query(Activity).filter(Activity.name == "Аксессуары").first()
        org6.activities = [activity_cars, activity_parts, activity_accessories]
        
        # ООО "КонсультантПлюс" - услуги, консультации
        org7 = db.query(Organization).filter(Organization.name == 'ООО "КонсультантПлюс"').first()
        activity_consult = db.query(Activity).filter(Activity.name == "Консультации").first()
        org7.activities = [activity_consult]
        
        db.commit()
        
        print("Тестовые данные успешно созданы!")
        print(f"Создано зданий: {db.query(Building).count()}")
        print(f"Создано деятельностей: {db.query(Activity).count()}")
        print(f"Создано организаций: {db.query(Organization).count()}")
        print(f"Создано телефонов: {db.query(Phone).count()}")
        
    except Exception as e:
        print(f"Ошибка при создании тестовых данных: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_data() 