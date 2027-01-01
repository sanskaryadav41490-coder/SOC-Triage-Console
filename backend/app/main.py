
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import engine, Base
from . import models
from .routes.alerts import router as alerts_router
from .routes.cases import router as cases_router
from .routes.reports import router as reports_router
from .routes.auth import router as auth_router
from .routes.settings import router as settings_router
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SOC Triage Console",
    description="AI-powered Security Alert Investigation System",
    version="1.0.0"
)

# Enable frontend-backend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173"
],
allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(alerts_router)
app.include_router(cases_router)
app.include_router(reports_router)
app.include_router(auth_router)
app.include_router(settings_router)


@app.get("/")
def home():
    return {
        "message": "SOC Triage Console is running!",
        "status": "healthy"
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "database": "connected"
    }
