
from backend.app.database import SessionLocal
from backend.app.models import Alert, AgentRun
from backend.app.agent.investigation_agent import investigate_alert


def test_agent():
    db = SessionLocal()

    try:
        alert = db.query(Alert).first()

        if not alert:
            print("No alerts found in database.")
            return

        print("\n--- AI AGENT INVESTIGATION ---")

        result = investigate_alert(db, alert.id)

        print(result)

        print("\n--- SAVED AGENT RUNS ---")

        runs = db.query(AgentRun).all()

        for run in runs:
            print({
                "alert_id": run.alert_id,
                "model": run.model_name,
                "status": run.status,
                "duration_ms": run.duration_ms
            })

    finally:
        db.close()


if __name__ == "__main__":
    test_agent()
