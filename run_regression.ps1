# Run Regression Tests Script
$ErrorActionPreference = "Stop"

Write-Host "Starting OrangeHRM REGRESSION Pack..." -ForegroundColor Magenta

# 1. Activate Virtual Environment
if (Test-Path ".\.venv\Scripts\activate.ps1") {
    Write-Host "Activating virtual environment..." -ForegroundColor Green
    .\.venv\Scripts\activate.ps1
}
else {
    Write-Error "Virtual environment not found!"
    exit 1
}

# 2. Set Headed Mode
$env:HEADED = "true"
Write-Host "Headed mode enabled" -ForegroundColor Yellow

# 3. Generate Auth State (Reuse if possible, but ensure valid)
Write-Host "Checking Authentication..." -ForegroundColor Cyan
python generate_auth_state.py

# 4. Run Regression Tests
Write-Host "Executing Regression Flows..." -ForegroundColor Magenta
# Clean previous regression results
if (Test-Path "allure-results-regression") { Remove-Item "allure-results-regression" -Recurse -Force }

# Run ONLY the regression folder
pytest "projects/PROJECT 1-OrangeHRM Application/tests/regression/" -v --alluredir="allure-results-regression" --reruns 2

# 5. Open Reports
Write-Host "Generating Regression Report..." -ForegroundColor Green
if (Get-Command "npx" -ErrorAction SilentlyContinue) {
    Write-Host "Launching Allure Dashboard..." -ForegroundColor Cyan
    npx -y allure-commandline serve allure-results-regression
}
else {
    Write-Warning "npx not found! Install Node.js to view reports."
}

Write-Host "Regression Run Complete!" -ForegroundColor Magenta
