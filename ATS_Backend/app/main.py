from fastapi import FastAPI
from app.api.v1 import auth, resumes, jobs
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ATS+", version="1.0")

app.include_router(auth.router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(resumes.router, prefix="/api/v1/resumes", tags=["Resumes"])
app.include_router(jobs.router, prefix="/api/v1/jobs", tags=["Jobs"])
