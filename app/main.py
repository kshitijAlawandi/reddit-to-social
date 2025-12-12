from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import engine, get_db
from app.models import Base, Subreddit, Subscriber, GeneratedContent, Publication
from app.workflow import run_workflow
from pydantic import BaseModel
from typing import List

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Reddit to Social Media Automation")

# Pydantic models
class SubredditCreate(BaseModel):
    name: str

class SubscriberCreate(BaseModel):
    email: str

class SubredditResponse(BaseModel):
    id: int
    name: str
    is_active: bool

class SubscriberResponse(BaseModel):
    id: int
    email: str
    is_active: bool

@app.get("/")
def read_root():
    return {"message": "Welcome to Reddit to Social Media Automation API"}

@app.post("/subreddits/", response_model=SubredditResponse)
def create_subreddit(subreddit: SubredditCreate, db: Session = Depends(get_db)):
    db_subreddit = Subreddit(name=subreddit.name)
    db.add(db_subreddit)
    db.commit()
    db.refresh(db_subreddit)
    return db_subreddit

@app.get("/subreddits/", response_model=List[SubredditResponse])
def read_subreddits(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    subreddits = db.query(Subreddit).offset(skip).limit(limit).all()
    return subreddits

@app.delete("/subreddits/{subreddit_id}")
def delete_subreddit(subreddit_id: int, db: Session = Depends(get_db)):
    db_subreddit = db.query(Subreddit).filter(Subreddit.id == subreddit_id).first()
    if not db_subreddit:
        raise HTTPException(status_code=404, detail="Subreddit not found")
    db.delete(db_subreddit)
    db.commit()
    return {"message": "Subreddit deleted"}

@app.post("/subscribers/", response_model=SubscriberResponse)
def create_subscriber(subscriber: SubscriberCreate, db: Session = Depends(get_db)):
    db_subscriber = Subscriber(email=subscriber.email)
    db.add(db_subscriber)
    db.commit()
    db.refresh(db_subscriber)
    return db_subscriber

@app.get("/subscribers/", response_model=List[SubscriberResponse])
def read_subscribers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    subscribers = db.query(Subscriber).offset(skip).limit(limit).all()
    return subscribers

@app.delete("/subscribers/{subscriber_id}")
def delete_subscriber(subscriber_id: int, db: Session = Depends(get_db)):
    db_subscriber = db.query(Subscriber).filter(Subscriber.id == subscriber_id).first()
    if not db_subscriber:
        raise HTTPException(status_code=404, detail="Subscriber not found")
    db.delete(db_subscriber)
    db.commit()
    return {"message": "Subscriber deleted"}

@app.post("/workflow/run")
def trigger_workflow():
    # In a real app, this should be async or background task
    try:
        run_workflow()
        return {"status": "Workflow executed successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history/")
def get_history(db: Session = Depends(get_db)):
    # Simple history view
    contents = db.query(GeneratedContent).order_by(GeneratedContent.created_at.desc()).limit(10).all()
    history = []
    for c in contents:
        history.append({
            "id": c.id,
            "created_at": c.created_at,
            "linkedin_summary": c.linkedin_summary[:100] + "...",
            "publications": [p.platform for p in c.publications]
        })
    return history
