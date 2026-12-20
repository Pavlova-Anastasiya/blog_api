from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import or_, select, text
from sqlalchemy.orm import Session

from blog_api.config import settings
from blog_api.database import get_db
from blog_api.models import Post, User
from blog_api.schemas import PostCreate, PostResponse, UserCreate, UserResponse

app = FastAPI(title=settings.app_name)


@app.get("/health")
def healthcheck(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}


@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    existing = db.scalar(
        select(User).where(
            or_(User.email == payload.email, User.username == payload.username)
        )
    )
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Пользователь с таким email или username уже существует",
        )

    user = User(
        username=payload.username,
        email=payload.email,
        hashed_password=payload.password,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.get("/users", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return list(db.scalars(select(User).order_by(User.id)))


@app.post("/posts", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
def create_post(
    payload: PostCreate,
    author_id: int,
    db: Session = Depends(get_db),
):
    author = db.get(User, author_id)
    if author is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Автор не найден",
        )

    post = Post(
        title=payload.title,
        content=payload.content,
        author_id=author_id,
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


@app.get("/posts", response_model=list[PostResponse])
def list_posts(db: Session = Depends(get_db)):
    return list(db.scalars(select(Post).order_by(Post.id.desc())))