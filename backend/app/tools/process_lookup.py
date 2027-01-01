
import json
from ..models import Event


def lookup_process(db, host=None, process_name=None):
    """
    Read-only process lookup using stored security events.
    """

    query = db.query(Event)

    if host:
        query = query.filter(Event.host == host)

    query = query.order_by(
        Event.timestamp.desc()
    ).limit(500)

    results = []

    for event in query.all():
        try:
            log_data = json.loads(event.raw_log)
        except (ValueError, TypeError):
            continue

        process = log_data.get("process")

        if not process:
            continue

        if isinstance(process, dict):
            name = process.get("name", "")
            parent = process.get("parent", "")
            pid = process.get("pid")
            ppid = process.get("ppid")
        else:
            name = str(process)
            parent = None
            pid = None
            ppid = None

        if process_name and process_name.lower() not in str(name).lower():
            continue

        results.append({
            "event_id": event.id,
            "host": event.host,
            "process_name": name,
            "parent_process": parent,
            "pid": pid,
            "parent_pid": ppid,
            "timestamp": (
                event.timestamp.isoformat()
                if event.timestamp else None
            )
        })

    return {
        "total_results": len(results),
        "processes": results
    }
