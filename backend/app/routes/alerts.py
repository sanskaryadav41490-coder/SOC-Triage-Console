
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..agent.investigation_agent import investigate_alert
from fastapi import HTTPException

from ..database import get_db
from ..models import Alert, Event

router = APIRouter(prefix="/api/alerts", tags=["Alerts"])


@router.get("/")
def get_alerts(db: Session = Depends(get_db)):
    alerts = db.query(Alert).all()

    result = []

    for alert in alerts:
        event = db.query(Event).filter(
            Event.id == alert.event_id
        ).first()

        result.append({
            "id": alert.id,
            "title": alert.title,
            "severity": alert.severity,
            "status": alert.status,
            "description": alert.description,
            "host": event.host if event else None,
            "created_at": (
                alert.created_at.isoformat()
                if alert.created_at else None
            )
        })

    return {
        "total_alerts": len(result),
        "alerts": result
    }


@router.get("/summary")
def get_alert_summary(db: Session = Depends(get_db)):
    total = db.query(Alert).count()

    high = db.query(Alert).filter(
        Alert.severity == "high"
    ).count()

    medium = db.query(Alert).filter(
        Alert.severity == "medium"
    ).count()

    low = db.query(Alert).filter(
        Alert.severity == "low"
    ).count()

    return {
        "total": total,
        "high": high,
        "medium": medium,
        "low": low
    }
@router.post("/{alert_id}/investigate")
def run_investigation(
    alert_id: int,
    db: Session = Depends(get_db)
):
    alert = db.query(Alert).filter(
        Alert.id == alert_id
    ).first()

    if not alert:
        raise HTTPException(
            status_code=404,
            detail="Alert not found"
        )

    result = investigate_alert(db, alert_id)

    return {
        "message": "Investigation completed",
        "investigation": result
    }
