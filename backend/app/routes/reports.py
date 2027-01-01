
from fastapi import APIRouter, Depends
from fastapi.responses import HTMLResponse, Response
from datetime import date
from sqlalchemy.orm import Session
from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

from ..database import get_db
from ..models import Alert, Case

router = APIRouter(prefix="/api/reports", tags=["Reports"])


@router.get("/daily")
def get_daily_report(db: Session = Depends(get_db)):

    total_alerts = db.query(Alert).count()

    high_alerts = db.query(Alert).filter(
        Alert.severity == "high"
    ).count()

    medium_alerts = db.query(Alert).filter(
        Alert.severity == "medium"
    ).count()

    low_alerts = db.query(Alert).filter(
        Alert.severity == "low"
    ).count()

    total_cases = db.query(Case).count()

    open_cases = db.query(Case).filter(
        Case.status == "open"
    ).count()

    closed_cases = db.query(Case).filter(
        Case.status == "closed"
    ).count()

    return {
        "report": "Daily Security Report",
        "total_alerts": total_alerts,
        "severity": {
            "high": high_alerts,
            "medium": medium_alerts,
            "low": low_alerts
        },
        "total_cases": total_cases,
        "open_cases": open_cases,
        "closed_cases": closed_cases
    }


@router.get("/daily/html", response_class=HTMLResponse)
def download_daily_report(db: Session = Depends(get_db)):

    total_alerts = db.query(Alert).count()
    high_alerts = db.query(Alert).filter(Alert.severity == "high").count()
    medium_alerts = db.query(Alert).filter(Alert.severity == "medium").count()
    low_alerts = db.query(Alert).filter(Alert.severity == "low").count()

    total_cases = db.query(Case).count()
    open_cases = db.query(Case).filter(Case.status == "open").count()
    closed_cases = db.query(Case).filter(Case.status == "closed").count()

    report_date = date.today().strftime("%d-%m-%Y")

    html = f"""
    <html>
    <head>
        <title>Daily Security Report</title>
    </head>
    <body>
        <h1>Daily Security Report</h1>
        <p>Date: {report_date}</p>

        <h2>Alert Summary</h2>
        <p>Total Alerts: {total_alerts}</p>
        <p>High: {high_alerts}</p>
        <p>Medium: {medium_alerts}</p>
        <p>Low: {low_alerts}</p>

        <h2>Case Summary</h2>
        <p>Total Cases: {total_cases}</p>
        <p>Open Cases: {open_cases}</p>
        <p>Closed Cases: {closed_cases}</p>
    </body>
    </html>
    """

    return HTMLResponse(content=html)

@router.get("/daily/pdf")
def download_daily_pdf(db: Session = Depends(get_db)):

    total_alerts = db.query(Alert).count()

    high_alerts = db.query(Alert).filter(
        Alert.severity == "high"
    ).count()

    medium_alerts = db.query(Alert).filter(
        Alert.severity == "medium"
    ).count()

    low_alerts = db.query(Alert).filter(
        Alert.severity == "low"
    ).count()

    total_cases = db.query(Case).count()

    open_cases = db.query(Case).filter(
        Case.status == "open"
    ).count()

    closed_cases = db.query(Case).filter(
        Case.status == "closed"
    ).count()

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph("Daily Security Report", styles["Title"])
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(f"Date: {date.today()}", styles["Normal"])
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph("Alert Summary", styles["Heading2"])
    )

    content.append(
        Paragraph(f"Total Alerts: {total_alerts}", styles["Normal"])
    )

    content.append(
        Paragraph(f"High Severity: {high_alerts}", styles["Normal"])
    )

    content.append(
        Paragraph(f"Medium Severity: {medium_alerts}", styles["Normal"])
    )

    content.append(
        Paragraph(f"Low Severity: {low_alerts}", styles["Normal"])
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph("Case Summary", styles["Heading2"])
    )

    content.append(
        Paragraph(f"Total Cases: {total_cases}", styles["Normal"])
    )

    content.append(
        Paragraph(f"Open Cases: {open_cases}", styles["Normal"])
    )

    content.append(
        Paragraph(f"Closed Cases: {closed_cases}", styles["Normal"])
    )

    pdf.build(content)

    buffer.seek(0)

    return Response(
        content=buffer.getvalue(),
        media_type="application/pdf",
        headers={
            "Content-Disposition": "attachment; filename=daily_security_report.pdf"
        }
    )
