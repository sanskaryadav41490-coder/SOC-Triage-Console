
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import engine, Base
from . import models
from .routes.alerts import router as alerts_router
from .routes.cases import router as cases_router
from .routes.reports import router as reports_router
from .routes.auth import router as auth_router
from .routes.settings import router as settings_router
import os
import json
from datetime import datetime
from .database import SessionLocal
from .models import Source, Event, Alert
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SOC Triage Console",
    description="AI-powered Security Alert Investigation System",
    version="1.0.0"
)
def seed_demo_alerts():
    if os.getenv("SEED_DEMO_DATA") != "true":
        return

    db = SessionLocal()

    try:
        if db.query(Alert).count() > 0:
            return

        source = Source(
            name="Demo Security Logs",
            source_type="synthetic"
        )
        db.add(source)
        db.flush()

        demos = [
            (
                "login_failed",
                "Possible Brute Force Attack",
                "high",
                "Synthetic demo: Multiple failed login attempts detected.",
                {"source_ip": "203.0.113.99", "username": "admin"}
            ),
            (
                "user_created",
                "New Administrator Account Created",
                "high",
                "Synthetic demo: A new administrator account was created.",
                {"username": "demo_admin"}
            ),
            (
                "powershell_execution",
                "Suspicious PowerShell Execution",
                "medium",
                "Synthetic demo: Suspicious PowerShell activity detected.",
                {"command": "demo suspicious command"}
            )
        ]

        for event_type, title, severity, description, details in demos:
            event = Event(
                source_id=source.id,
                event_type=event_type,
                timestamp=datetime.utcnow(),
                raw_log=json.dumps(details),
                host="DEMO-WINDOWS-PC"
            )
            db.add(event)
            db.flush()

            db.add(Alert(
                event_id=event.id,
                title=title,
                severity=severity,
                description=description
            ))

        db.commit()
        print("3 synthetic demo alerts created.")

    except Exception as error:
        db.rollback()
        print("Demo seeding failed:", error)

    finally:
        db.close()


@app.on_event("startup")
def startup_seed():
    seed_demo_alerts()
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
