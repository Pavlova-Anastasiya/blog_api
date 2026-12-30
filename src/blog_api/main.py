from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from blog_api.config import settings
from blog_api.database import get_db
from blog_api.routers import auth, posts, users

app = FastAPI(title=settings.app_name)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)


@app.get("/health")
def healthcheck(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}