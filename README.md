# Blog API

Учебный backend-сервис блога на FastAPI, PostgreSQL, SQLAlchemy 2 и Alembic с JWT-аутентификацией и проверкой прав на посты.

## Стек
- Python 3.12, `uv`
- FastAPI, Uvicorn
- SQLAlchemy 2, Alembic
- Pydantic (`pydantic[email]`, `pydantic-settings`)
- PostgreSQL
- `pwdlib`, `PyJWT`, `python-multipart`

## Структура проекта
- `src/blog_api/main.py` — точка входа, `/health`, подключение роутеров (`auth`, `users`, `posts`)
- `src/blog_api/config.py` — настройки приложения (БД и параметры JWT)
- `src/blog_api/database.py` — подключение к БД, сессии и зависимость `get_db`
- `src/blog_api/security.py` — хэширование паролей (`pwdlib`) и выпуск/проверка JWT (`PyJWT`)
- `src/blog_api/deps.py` — зависимости аутентификации (`get_current_user`)
- `src/blog_api/models.py` — SQLAlchemy-модели `User` и `Post` (связь один-ко-многим)
- `src/blog_api/schemas.py` — Pydantic-схемы запросов, ответов и токена
- `src/blog_api/routers/auth.py` — эндпоинты `/auth`
- `src/blog_api/routers/users.py` — эндпоинты `/users`
- `src/blog_api/routers/posts.py` — CRUD-эндпоинты `/posts` с проверкой авторства
- `alembic/` — миграции базы данных

## Эндпоинты
- `GET /health` — проверка работы сервиса и БД (`200`)
- `POST /auth/login` — вход по логину/email и паролю (OAuth2 form), выдача JWT `access_token` (`200` / `401`)
- `GET /users` — список пользователей (`200`)
- `POST /users` — создание пользователя (`201`, при дубликате email/username — `409`)
- `DELETE /users/{user_id}` — удаление пользователя (`204` / `404`)
- `GET /posts` — список постов (`200`)
- `GET /posts/{post_id}` — получение поста по ID (`200` / `404`)
- `POST /posts` — создание поста от текущего пользователя по токену (`201`, без токена — `401`)
- `PATCH /posts/{post_id}` — частичное обновление своего поста (`200`, без токена — `401`, чужой пост — `403`, не найден — `404`)
- `DELETE /posts/{post_id}` — удаление своего поста (`204`, без токена — `401`, чужой пост — `403`, не найден — `404`)

## Запуск
1. Установить зависимости: `uv sync`
2. Заполнить `.env` (`DATABASE_URL`, `SECRET_KEY`, при необходимости `ALGORITHM` и `ACCESS_TOKEN_EXPIRE_MINUTES`).
3. Применить миграции: `uv run alembic upgrade head`
4. Запустить сервер: `uv run uvicorn blog_api.main:app --reload` (если `src` не подхватывается: `--app-dir src`)

Swagger UI: `[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)`