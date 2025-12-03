@echo off
echo ========================================
echo GitHub Upload Script
echo ========================================
echo.
echo Repository: https://github.com/akash-rathod01/orangehrm-ai-testing
echo.

cd /d "d:\AntiGravity_Projects\ai_playwright_automation_blueprint"

echo [1/6] Initializing Git repository...
git init
if %errorlevel% neq 0 (
    echo ERROR: Git init failed
    pause
    exit /b 1
)
echo SUCCESS
echo.

echo [2/6] Adding all files...
git add .
if %errorlevel% neq 0 (
    echo ERROR: Git add failed
    pause
    exit /b 1
)
echo SUCCESS
echo.

echo [3/6] Creating commit...
git commit -m "Initial commit: AI-Powered OrangeHRM Testing Framework - 94 tests, AI self-healing, comprehensive reporting"
if %errorlevel% neq 0 (
    echo ERROR: Git commit failed
    pause
    exit /b 1
)
echo SUCCESS
echo.

echo [4/6] Adding remote repository...
git remote add origin https://github.com/akash-rathod01/orangehrm-ai-testing.git 2>nul
if %errorlevel% neq 0 (
    git remote set-url origin https://github.com/akash-rathod01/orangehrm-ai-testing.git
)
echo SUCCESS
echo.

echo [5/6] Setting branch to main...
git branch -M main
if %errorlevel% neq 0 (
    echo ERROR: Branch rename failed
    pause
    exit /b 1
)
echo SUCCESS
echo.

echo [6/6] Pushing to GitHub...
echo.
echo You will be prompted for credentials:
echo   Username: akash-rathod01
echo   Password: Use your Personal Access Token
echo.
git push -u origin main
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Push failed
    echo.
    echo Common issues:
    echo   1. Wrong credentials - Use Personal Access Token as password
    echo   2. Repository not created on GitHub
    echo   3. Network issues
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS! Project uploaded to GitHub!
echo ========================================
echo.
echo View your repository at:
echo https://github.com/akash-rathod01/orangehrm-ai-testing
echo.
pause
