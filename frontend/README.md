# SOC Triage Console

An AI-powered Security Operations Center (SOC) Triage Console designed for small offices to monitor security alerts, investigate suspicious activities, and manage security cases locally.

## Project Overview

SOC Triage Console is a security monitoring and investigation application that collects system logs, detects suspicious activities, generates security alerts, and helps analysts investigate potential threats using AI.

The application provides a web-based dashboard where analysts can review alerts, manage cases, update verdicts, add comments, and generate security reports.

## Key Features

- Analyst Login
- Security Dashboard
- Windows and Linux Log Ingestion
- Security Alert Detection
- AI-powered Alert Investigation
- OpenRouter AI Integration
- NVIDIA NIM Provider Configuration
- Case Management
- Analyst Verdict Management
- Case Comments
- Case Closing and Tracking
- Daily Security Reports
- HTML Report Generation
- PDF Report Download
- SQLite Database Storage

## Technologies Used

**Frontend**
- React.js
- JavaScript
- HTML
- CSS
- Vite

**Backend**
- Python
- FastAPI
- SQLAlchemy
- SQLite

**AI Integration**
- OpenRouter
- NVIDIA NIM

**Development Tools**
- Visual Studio Code
- Git and GitHub
- MySQL Workbench (SQL practice)

## Project Structure

```text
SOC-Triage-Console/
│
├── backend/
│   └── app/
│       ├── routes/
│       ├── ingestion/
│       ├── database.py
│       ├── models.py
│       └── main.py
│
├── frontend/
│   └── src/
│       ├── App.jsx
│       └── App.css
│
├── data/
├── venv/
├── .env
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SOC-Triage-Console
```

### 2. Backend Setup

Create and activate a Python virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Start the backend server:

```bash
uvicorn backend.app.main:app --reload --port 8001
```

Backend URL:

http://127.0.0.1:8001

API Documentation:

http://127.0.0.1:8001/docs

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

http://localhost:5173

## AI Configuration

The application supports AI provider configuration through the AI Settings section.

Supported providers:
- OpenRouter
- NVIDIA NIM

The analyst can select an AI provider and enter their own API key through the settings interface.

**Security Note:** Never upload API keys or sensitive credentials to GitHub. Keep the `.env` file private.

## Case Management

Analysts can:

1. Review generated security alerts.
2. Create and manage security cases.
3. Run AI investigations.
4. Update analyst verdicts.
5. Add investigation comments.
6. Close cases with a closing reason.

## Security Reports

The application provides daily security reports containing:

- Total security alerts
- High, medium, and low severity alerts
- Total cases
- Open cases
- Closed cases

Reports can be viewed in HTML format and downloaded as PDF files.

## Database

SQLite is used for local database storage.

The database stores:
- Security events
- Alerts
- Cases
- Investigation records
- Analyst comments
- User information

## Project Objective

The main objective is to provide small offices with an installable, AI-assisted security triage solution that helps analysts investigate security alerts while keeping log data within the local environment.

AI-generated investigation results are suggestions. The analyst remains responsible for the final security verdict.

## Author

Developed as part of the Cehpoint AI Engineering Internship Project.