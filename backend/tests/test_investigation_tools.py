
from backend.app.database import SessionLocal
from backend.app.tools.log_search import search_logs
from backend.app.tools.ip_reputation import check_ip_reputation
from backend.app.tools.process_lookup import lookup_process
from backend.app.tools.case_lookup import lookup_past_cases


def test_investigation_tools():
    db = SessionLocal()

    try:
        print("\n--- LOG SEARCH ---")
        print(search_logs(db, limit=5))

        print("\n--- IP REPUTATION ---")
        print(check_ip_reputation("203.0.113.99"))

        print("\n--- PROCESS LOOKUP ---")
        print(lookup_process(db))

        print("\n--- PAST CASE LOOKUP ---")
        print(lookup_past_cases(db))

    finally:
        db.close()


if __name__ == "__main__":
    test_investigation_tools()
