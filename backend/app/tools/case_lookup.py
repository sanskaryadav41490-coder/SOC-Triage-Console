
from ..models import Case, Alert


def lookup_past_cases(db, keyword=None, limit=20):
    """
    Read-only search for previously recorded security cases.
    """

    query = (
        db.query(Case, Alert)
        .join(Alert, Case.alert_id == Alert.id)
    )

    if keyword:
        query = query.filter(
            Alert.title.contains(keyword)
        )

    results = query.limit(min(limit, 50)).all()

    cases = []

    for case, alert in results:
        cases.append({
            "case_id": case.id,
            "alert_id": alert.id,
            "alert_title": alert.title,
            "severity": alert.severity,
            "verdict": case.verdict,
            "status": case.status,
            "closing_reason": case.closing_reason
        })

    return {
        "total_results": len(cases),
        "past_cases": cases
    }
