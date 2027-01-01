
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Case, Alert, CaseComment, AgentRun

router = APIRouter(prefix="/api/cases", tags=["Cases"])


# Create a new case
@router.post("/")
def create_case(data: dict, db: Session = Depends(get_db)):

    alert = db.query(Alert).filter(
        Alert.id == data.get("alert_id")
    ).first()

    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")

    existing = db.query(Case).filter(
        Case.alert_id == alert.id
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Case already exists")

    new_case = Case(
        alert_id=alert.id,
        assigned_to=data.get("assigned_to", "Analyst"),
        status="open",
        verdict="needs_review"
    )

    db.add(new_case)
    db.commit()
    db.refresh(new_case)

    return {
        "message": "Case created successfully",
        "case_id": new_case.id,
        "alert_id": new_case.alert_id,
        "status": new_case.status
    }


# Get all cases
@router.get("/")
def get_cases(db: Session = Depends(get_db)):

    cases = db.query(Case).all()
    result = []

    for case in cases:
        alert = db.query(Alert).filter(
            Alert.id == case.alert_id
        ).first()

        result.append({
            "case_id": case.id,
            "alert_id": case.alert_id,
            "alert_title": alert.title if alert else None,
            "severity": alert.severity if alert else None,
            "assigned_to": case.assigned_to,
            "verdict": case.verdict,
            "status": case.status,
            "closing_reason": case.closing_reason
        })

    return {"total_cases": len(result), "cases": result}


# Get case details
@router.get("/{case_id}")
def get_case_details(case_id: int, db: Session = Depends(get_db)):

    case = db.query(Case).filter(Case.id == case_id).first()

    if not case:
        raise HTTPException(status_code=404, detail="Case not found")

    alert = db.query(Alert).filter(
        Alert.id == case.alert_id
    ).first()

    comments = db.query(CaseComment).filter(
        CaseComment.case_id == case.id
    ).all()

    agent_runs = (
    db.query(AgentRun)
    .filter(AgentRun.alert_id == case.alert_id)
    .order_by(AgentRun.id.desc())
    .all()
)
    return {
    "case_id": case.id,
    "alert_id": case.alert_id,
    "alert_title": alert.title if alert else None,
    "severity": alert.severity if alert else None,
    "assigned_to": case.assigned_to,
    "verdict": case.verdict,
    "status": case.status,
    "closing_reason": case.closing_reason,

    "comments": [
        {
            "id": c.id,
            "analyst_name": c.analyst_name,
            "comment": c.comment,
            "created_at": c.created_at.isoformat() if c.created_at else None
        }
        for c in comments
    ],

    "investigations": [
        {
            "id": run.id,
            "model": run.model_name,
            "model_name": run.model_name,
            "status": run.status,
            "trace": run.trace,
            "duration_ms": run.duration_ms
        }
        for run in agent_runs
    ]
}
@router.patch("/{case_id}/verdict")
def update_verdict(
    case_id: int,
    data: dict,
    db: Session = Depends(get_db)
):
    case = db.query(Case).filter(Case.id == case_id).first()

    if not case:
        raise HTTPException(status_code=404, detail="Case not found")

    verdict = data.get("verdict")

    if verdict not in ["suspicious", "benign", "needs_review"]:
        raise HTTPException(status_code=400, detail="Invalid verdict")

    case.verdict = verdict
    db.commit()
    db.refresh(case)

    return {
        "message": "Verdict updated successfully",
        "case_id": case.id,
        "verdict": case.verdict
    }

@router.post("/{case_id}/comments")
def add_case_comment(
    case_id: int,
    data: dict,
    db: Session = Depends(get_db)
):
    case = db.query(Case).filter(Case.id == case_id).first()

    if not case:
        raise HTTPException(status_code=404, detail="Case not found")

    analyst_name = data.get("analyst_name", "Analyst")
    comment_text = data.get("comment", "").strip()

    if not comment_text:
        raise HTTPException(status_code=400, detail="Comment cannot be empty")

    new_comment = CaseComment(
        case_id=case.id,
        analyst_name=analyst_name,
        comment=comment_text
    )

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    return {
        "message": "Comment added successfully",
        "comment_id": new_comment.id,
        "analyst_name": new_comment.analyst_name,
        "comment": new_comment.comment
    }
@router.patch("/{case_id}/close")
def close_case(
    case_id: int,
    data: dict,
    db: Session = Depends(get_db)
):
    case = db.query(Case).filter(Case.id == case_id).first()

    if not case:
        raise HTTPException(status_code=404, detail="Case not found")

    closing_reason = data.get("closing_reason", "").strip()

    if not closing_reason:
        raise HTTPException(
            status_code=400,
            detail="Closing reason is required"
        )

    case.status = "closed"
    case.closing_reason = closing_reason

    db.commit()
    db.refresh(case)

    return {
        "message": "Case closed successfully",
        "case_id": case.id,
        "status": case.status,
        "closing_reason": case.closing_reason
    }