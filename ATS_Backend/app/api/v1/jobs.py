from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.job import JobCreate
from app.models.job import Job
from app.core.database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    new_job = Job(**job.dict())
    db.add(new_job)
    db.commit()
    return {"message": "Job created"}
