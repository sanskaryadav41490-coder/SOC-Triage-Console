
import json
from pathlib import Path
from datetime import datetime

from backend.app.database import SessionLocal
from backend.app.models import Source, Event

LOG_FILE = Path("data/sample_logs/synthetic_events.jsonl")

def ingest_logs():
    db = SessionLocal()

    try:
        source_cache = {}

        with LOG_FILE.open("r", encoding="utf-8") as file:
            for line in file:
                log = json.loads(line)

                source_name = log["source"]

                if source_name not in source_cache:
                    source = Source(
                        name=source_name,
                        source_type=source_name
                    )
                    db.add(source)
                    db.flush()
                    source_cache[source_name] = source.id

                event = Event(
                    source_id=source_cache[source_name],
                    event_type=log["event_type"],
                    timestamp=datetime.fromisoformat(log["timestamp"]),
                    raw_log=json.dumps(log),
                    host=log["host"]
                )

                db.add(event)

        db.commit()

        total = db.query(Event).count()
        print("Log ingestion completed!")
        print(f"Total events in database: {total}")

    except Exception as error:
        db.rollback()
        print("Ingestion failed:", error)

    finally:
        db.close()


if __name__ == "__main__":
    ingest_logs()
