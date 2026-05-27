first-sqlalchemy

Песочница для изучения SQLAlchemy 2.0 (асинхронный режим)

Стек:
- Python 3.14
- FastAPI
- SQLAlchemy 2.0 (async)
- Alembic (миграции)
- PostgreSQL
- Docker Compose
- pytest + aiohttp

Запуск:
docker compose up -d --build
API: http://localhost:8000

Миграции:
alembic upgrade head
alembic revision --autogenerate -m "описание"

Тесты:
pytest tests/ -v

Эндпоинты:
POST /users - создать пользователя
GET /users - список всех
GET /users/{id} - получить одного

Что внутри:
- Асинхронный движок + фабрика сессий
- Модель User (Mapped)
- Миграции через Alembic
- Сериализация через mappings().all()
- Обработка IntegrityError
- Интеграционные тесты (aiohttp)

Особенности:
- Тип id - BIGSERIAL (миграция)
- Volume для PostgreSQL
- Подсветка типов (Mapped)

Статус: завершён, учебный проект