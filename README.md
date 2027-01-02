# SOC Triage Console

**AI-Powered Security Operations Center (SOC) Triage Console**

## Project Overview

SOC Triage Console is an AI-assisted security monitoring and investigation application designed for small offices.

It helps analysts monitor security events, detect suspicious activities, investigate alerts using AI assistance, manage security cases, and generate security reports.

The analyst remains responsible for reviewing AI findings and making final security decisions.

## Features

- Analyst Login and Authentication
- Security Alerts Dashboard
- Synthetic Security Log Generation
- Log Ingestion and Database Storage
- Automated Security Detection
- AI-Powered Alert Investigation
- Case Management
- Analyst Verdict Management
- Case Comments and Closing Reasons
- Daily Security Reports
- HTML and PDF Report Generation
- OpenRouter and NVIDIA NIM Provider Options
- SQLite Database

## Technologies Used

**Frontend:** React.js, JavaScript, HTML5, CSS3, Vite

**Backend:** Python, FastAPI, SQLAlchemy, REST API

**Database:** SQLite

**AI Integration:** OpenRouter, NVIDIA NIM

**Tools:** VS Code, Git, GitHub

## Installation and Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git

### 1. Clone Repository

```bash
git clone https://github.com/sanskaryadav41490-coder/SOC-Triage-Console.git
cd SOC-Triage-Console
```

### 2. Backend Setup

Create virtual environment:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r backend/requirements.txt
```

Start backend:

```bash
uvicorn backend.app.main:app --reload --port 8001
```

Backend: http://127.0.0.1:8001

API Documentation: http://127.0.0.1:8001/docs

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

## Log Generation and Detection

From the project root, activate the backend virtual environment.

Generate synthetic security logs:

```bash
python backend/app/ingestion/generate_logs.py
```

Ingest generated logs:

```bash
python -m backend.app.ingestion.ingest_logs
```

Run security detection:

```bash
python -m backend.app.detection
```

These commands demonstrate the local synthetic log processing workflow.

## AI Configuration

1. Open the application.
2. Navigate to AI Settings.
3. Select OpenRouter or NVIDIA NIM.
4. Enter your own API key.
5. Save the settings.
6. Use AI Investigation to investigate security alerts.

Never commit API keys, passwords, or `.env` files to GitHub.

## Case Management

Analysts can:

- Review security cases.
- Update case verdicts.
- Add investigation comments.
- Close cases with a closing reason.
- Monitor case status.

## Reports

The Reports section provides security summaries, including alert severity and case status.

Reports can be viewed in HTML format and downloaded as PDF.

## Database

SQLite is used for local application data storage, including security events, alerts, cases, analyst comments, and investigation records.

## Deployment

Frontend: https://soc-triage-console-jet.vercel.app

Backend: https://soc-triage-console-jvwu.onrender.com

GitHub: https://github.com/sanskaryadav41490-coder/SOC-Triage-Console

The hosted deployment includes synthetic demo alerts. Local log ingestion is intended to run in the local environment.

## Project Objective

The objective is to provide small offices with an installable AI-assisted SOC triage solution that helps analysts investigate security alerts while keeping final decisions under human control.

**Project:** SOC Triage Console