# Blog API

Учебный backend-сервис блога на FastAPI, PostgreSQL, SQLAlchemy 2 и Alembic.

## Стек
- Python 3.12, `uv`
- FastAPI, Uvicorn
- SQLAlchemy 2, Alembic
- Pydantic (`pydantic[email]`)
- PostgreSQL

## Структура проекта
- `src/blog_api/main.py` — точка входа, `/health`, подключение роутеров
- `src/blog_api/config.py` — настройки приложения
- `src/blog_api/database.py` — подключение к БД, сессии и зависимость `get_db`
- `src/blog_api/models.py` — SQLAlchemy-модели `User` и `Post` (связь один-ко-многим)
- `src/blog_api/schemas.py` — Pydantic-схемы запросов и ответов
- `src/blog_api/routers/users.py` — эндпоинты `/users`
- `src/blog_api/routers/posts.py` — CRUD-эндпоинты `/posts`
- `alembic/` — миграции базы данных

## Эндпоинты
- `GET /health` — проверка работы сервиса (`200`)
- `GET /users` — список пользователей (`200`)
- `POST /users` — создание пользователя (`201`, при дубликате email/username — `409`)
- `POST /posts?author_id={id}` — создание поста (`201`, если автор не найден — `404`)
- `GET /posts` — список постов (`200`)
- `GET /posts/{post_id}` — получение поста по ID (`200` / `404`)
- `PATCH /posts/{post_id}` — частичное обновление поста (`200` / `404`)
- `DELETE /posts/{post_id}` — удаление поста (`204` / `404`)

## Запуск
1. Установить зависимости:
   ```bash
   uv sync
   ```
2. Настроить переменные окружения для подключения к PostgreSQL.
3. Применить миграции:
   ```bash
   uv run alembic upgrade head
   ```
4. Запустить сервер:
   ```bash
   uv run uvicorn blog_api.main:app --app-dir src --reload
   ```

Интерактивная документация (Swagger UI): `http://127.0.0.1:8000/docs`