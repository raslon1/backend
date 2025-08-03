# REST API приложение для справочника организаций

REST API приложение для управления справочником организаций, зданий и деятельности, построенное на FastAPI

### Требования
- Docker и Docker Compose
- Python 3.11+ (для локальной разработки)

### Развертывание с Docker

1. **Клонируйте репозиторий:**
```bash
git clone <repository-url>
```

2. **Создайте файл .env**

```env
DB_USER=postgres
DB_PASSWORD=password
DB_NAME=organizations_db
DB_PORT=5432
DB_HOST=db
API_KEY=key-key
API_KEY_HEADER=X-API-Key
APP_NAME=REST API приложение для справочника организаций
```

3. **Запустите приложение:**
```bash
docker-compose up --build
```

Приложение будет доступно по адресу: http://localhost:8000

### Локальная разработка

1. **Установите зависимости:**

```bash
pip install -r requirements.txt
```

2. **Настройте базу данных PostgreSQL**

3. **Создайте файл .env:**

```env
DB_USER=postgres
DB_PASSWORD=password
DB_NAME=organizations_db
DB_PORT=5432
DB_HOST=db
API_KEY=key-key
API_KEY_HEADER=X-API-Key
APP_NAME=REST API приложение для справочника организаций
```

4. **Запустите миграции:**
```bash
alembic upgrade head
```

5. **Заполните базу тестовыми данными:**
```bash
python -m app.seed_data
```

6. **Запустите приложение:**
```bash
uvicorn app.main:app --reload
```
