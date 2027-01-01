# SOC Triage Console

**AI-Powered Security Operations Center (SOC) Triage Console**

## Project Overview

SOC Triage Console is an AI-powered security monitoring and investigation application designed for small offices.

It helps security analysts monitor security alerts, investigate suspicious activities, manage security cases, and generate reports using AI assistance.

The application uses local log storage and provides an analyst-friendly dashboard.

## Features

- Analyst Login
- Security Alerts Dashboard
- Windows/Linux Security Log Ingestion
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

### Frontend
- React.js
- JavaScript
- HTML5
- CSS3
- Vite

### Backend
- Python
- FastAPI
- SQLAlchemy
- SQLite
- REST API

### AI Integration
- OpenRouter
- NVIDIA NIM

### Development Tools
- Visual Studio Code
- Git
- GitHub

## Project Structure

```text
SOC-Triage-Console/
│
├── backend/
│   ├── app/
│   │   ├── agent/
│   │   ├── ingestion/
│   │   ├── routes/
│   │   ├── tools/
│   │   ├── database.py
│   │   ├── detection.py
│   │   ├── main.py
│   │   └── models.py
│   ├── tests/
│   └── requirements.txt
│
├── data/
│   └── sample_logs/
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── start.ps1
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sanskaryadav41490-coder/SOC-Triage-Console.git
cd SOC-Triage-Console
```

### 2. Backend Setup

Create and activate a Python virtual environment.

```powershell
python -m venv venv
.\venv\Scripts\Activate
```

Install backend dependencies:

```bash
pip install -r backend/requirements.txt
```

Start the backend server:

```bash
uvicorn backend.app.main:app --reload --port 8001
```

Backend API:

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

Open the frontend:

http://localhost:5173

## AI Configuration

1. Open the application.
2. Navigate to AI Settings.
3. Select an AI provider (OpenRouter or NVIDIA NIM).
4. Enter your own API key.
5. Save the AI settings.
6. Use AI Investigation to investigate security alerts.

**Security Note:** Never upload API keys, passwords, or `.env` files to GitHub.

## Case Management

The application allows analysts to:

- Create and review security cases.
- Update case verdicts.
- Add investigation comments.
- Close cases with a closing reason.
- Monitor case status.

## Reports

The Reports section provides security summaries, including:

- Total security alerts.
- High, medium, and low severity alerts.
- Total cases.
- Open and closed cases.

Reports can be viewed in HTML format and downloaded as PDF.

## Database

SQLite is used for local data storage.

The database stores security events, alerts, cases, analyst comments, and investigation information.

## Project Objective

The main objective of this project is to develop an installable and AI-assisted SOC triage solution for small offices.

It helps analysts investigate security alerts efficiently while keeping the analyst responsible for final security decisions.

---

**Project Name:** SOC Triage Console

**Developer:** Sanskar Yadav

**GitHub Repository:** https://github.com/sanskaryadav41490-coder/SOC-Triage-Console