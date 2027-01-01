
Write-Host "Starting SOC Triage Console..." -ForegroundColor Cyan

docker compose up -d --build

if ($LASTEXITCODE -ne 0) {
    Write-Host "Something went wrong!" -ForegroundColor Red
    exit 1
}

Write-Host "SOC Triage Console Started Successfully!" -ForegroundColor Green
Write-Host "Frontend: http://localhost:5173/"
Write-Host "Backend: http://127.0.0.1:8000/docs"
