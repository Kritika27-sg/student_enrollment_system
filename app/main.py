
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

from app.database.db import Base, engine
from app.routers import students, courses, enrollments
from app.routers import auth

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="🎓 Enrollify API",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router,        prefix="/api/v1")
app.include_router(students.router,    prefix="/api/v1")
app.include_router(courses.router,     prefix="/api/v1")
app.include_router(enrollments.router, prefix="/api/v1")


@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Welcome to Enrollify API!",
        "docs": "/docs",
        "version": "2.0.0",
        "auth": "JWT Bearer Token required for all /api/v1/ routes except /auth/login and /auth/register"
    }


@app.get("/health", tags=["Root"])
def health():
    return {"status": "healthy"}
