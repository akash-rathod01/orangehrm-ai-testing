# Run Tests Script
$ErrorActionPreference = "Stop"

Write-Host "Starting OrangeHRM Test Suite..." -ForegroundColor Cyan

# 1. Activate Virtual Environment
if (Test-Path ".\.venv\Scripts\activate.ps1") {
    Write-Host "Activating virtual environment..." -ForegroundColor Green
    .\.venv\Scripts\activate.ps1
}
else {
    Write-Error "Virtual environment not found! Please run 'python -m venv .venv' and install requirements."
    exit 1
}

# 2. Set Headed Mode
$env:HEADED = "true"
Write-Host "Headed mode enabled (Browser will be visible)" -ForegroundColor Yellow

# 3. Generate Auth State (Login Once)
Write-Host "Generating Authentication State..." -ForegroundColor Cyan
python generate_auth_state.py
if ($LASTEXITCODE -ne 0) {
    Write-Error "Failed to generate authentication state!"
    exit 1
}

# 4. Run Tests
Write-Host "Executing tests..." -ForegroundColor Cyan
# Clean previous results
if (Test-Path "allure-results") { Remove-Item "allure-results" -Recurse -Force }
# Added --reruns 2 for flaky test management
# Exclude regression folder to keep this as a "Smoke Suite"
pytest "projects/PROJECT 1-OrangeHRM Application/tests/" -v --alluredir="allure-results" --reruns 2 --ignore="projects/PROJECT 1-OrangeHRM Application/tests/regression/"

# 4. Open Reports
Write-Host "Generating Allure Report..." -ForegroundColor Green
# Check if npx is available
if (Get-Command "npx" -ErrorAction SilentlyContinue) {
    Write-Host "Launching Allure Dashboard..." -ForegroundColor Cyan
    # Use npx to run allure-commandline without installing java/allure manually
    npx -y allure-commandline serve allure-results
}
else {
    Write-Warning "npx not found! Cannot launch Allure Report automatically."
    Write-Host "To view the report, install Node.js and run: npx allure-commandline serve allure-results" -ForegroundColor Yellow
}

Write-Host "Done!" -ForegroundColor Cyan
