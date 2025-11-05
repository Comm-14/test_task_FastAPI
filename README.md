# Todo API (FastAPI + PostgreSQL)

Простое REST API для управления задачами с поддержкой CRUD и фильтрации.

## Функции

- 5 эндпоинтов: `list`, `get`, `create`, `update`, `delete`
- Фильтрация в `/todos`: `?completed=true`, `?title=купить`
- Полная Swagger-документация
- Поддержка Docker и Docker Compose

## Структура проекта
todo-api/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── crud.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

## Создать и заполнить .env файл по шаблону
#PostgreSQL
POSTGRES_DB=todo_db
POSTGRES_USER=user
POSTGRES_PASSWORD=password
POSTGRES_PORT=5432
POSTGRES_CONTAINER_NAME=postgres_db

PGADMIN_EMAIL=admin@admin.com
PGADMIN_PASSWORD=admin123

## Запуск
```bash
docker-compose up --build

API: http://localhost:8000/docs
pgAdmin: http://localhost:8080