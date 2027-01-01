
import json
from sqlalchemy.orm import Session
from ..models import Event


def search_logs(
    db: Session,
    host=None,
    username=None,
    source_ip=None,
    keyword=None,
    limit=50
):
    """
    Read-only tool to search security logs.
    """

    query = db.query(Event)

    if host:
        query = query.filter(Event.host == host)

    if username:
        query = query.filter(
            Event.raw_log.contains(username)
        )

    if source_ip:
        query = query.filter(
            Event.raw_log.contains(source_ip)
        )

    if keyword:
        query = query.filter(
            Event.raw_log.contains(keyword)
        )

    results = query.order_by(
        Event.timestamp.desc()
    ).limit(min(limit, 100)).all()

    evidence = []

    for event in results:
        evidence.append({
            "event_id": event.id,
            "timestamp": (
                event.timestamp.isoformat()
                if event.timestamp else None
            ),
            "host": event.host,
            "event_type": event.event_type,
            "raw_log": json.loads(event.raw_log)
        })

    return {
        "total_results": len(evidence),
        "evidence": evidence
    }
                        