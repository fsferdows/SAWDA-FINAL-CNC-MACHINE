from fastapi import FastAPI
from contextlib import asynccontextmanager
from backend.scheduler import start_scheduler, stop_scheduler
from backend.database import engine, Base
import backend.models

# Initialize the database automatically
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Start the scheduler when the app starts
    start_scheduler()
    yield
    # Shutdown the scheduler when the app stops
    stop_scheduler()

app = FastAPI(
    title="Automated Social Media Manager API",
    description="Backend engine for automating social media management.",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Social Media Manager API"}

from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models import Post
from backend.ai_module import AIManager

class PostCreate(BaseModel):
    topic: str
    platform: str
    scheduled_time: datetime

class PostResponse(BaseModel):
    id: int
    content: str
    platform: str
    scheduled_time: datetime
    status: str

    model_config = ConfigDict(from_attributes=True)

@app.post("/api/generate-and-schedule", response_model=PostResponse)
def generate_and_schedule_post(post_req: PostCreate, db: Session = Depends(get_db)):
    # 1. Generate content using AI
    ai = AIManager()
    generated_content = ai.generate_post(post_req.topic, post_req.platform)

    # 2. Save to database
    new_post = Post(
        content=generated_content,
        platform=post_req.platform,
        scheduled_time=post_req.scheduled_time,
        status="pending"
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post

@app.get("/api/posts", response_model=List[PostResponse])
def get_scheduled_posts(db: Session = Depends(get_db)):
    posts = db.query(Post).order_by(Post.scheduled_time.asc()).all()
    return posts

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
