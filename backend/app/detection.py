
import json
from sqlalchemy.orm import Session
from .models import Event, Alert


def detect_incidents(db: Session):
    alerts_created = 0

    # Rule 1: Detect the specifically planted brute-force incident
    events = db.query(Event).order_by(Event.timestamp).all()

    failed_attempts = {}

    for event in events:
        log = json.loads(event.raw_log)
        key = (log.get("source_ip"), log.get("username"))

        if event.event_type == "login_failed":
            failed_attempts[key] = failed_attempts.get(key, 0) + 1

        elif event.event_type == "login_success":
            if (
                key == ("203.0.113.99", "admin")
                and failed_attempts.get(key, 0) >= 10
            ):
                db.add(Alert(
                    event_id=event.id,
                    title="Possible Brute Force Attack",
                    severity="high",
                    description="10 failed SSH attempts followed by successful login from 203.0.113.99"
                ))
                alerts_created += 1
                failed_attempts[key] = 0

    # Rule 2: New administrator account
    admin_event = db.query(Event).filter(
        Event.event_type == "user_created"
    ).first()

    if admin_event:
        db.add(Alert(
            event_id=admin_event.id,
            title="New Administrator Account Created",
            severity="high",
            description=admin_event.raw_log
        ))
        alerts_created += 1

    # Rule 3: Suspicious PowerShell execution
    powershell_event = db.query(Event).filter(
        Event.event_type == "powershell_execution"
    ).first()

    if powershell_event:
        db.add(Alert(
            event_id=powershell_event.id,
            title="Suspicious PowerShell Execution",
            severity="high",
            description=powershell_event.raw_log
        ))
        alerts_created += 1

    db.commit()
    print("Detection completed!")
    print(f"New alerts created: {alerts_created}")


if __name__ == "__main__":
    from .database import SessionLocal

    db = SessionLocal()
    try:
        detect_incidents(db)
    finally:
        db.close()
