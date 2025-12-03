# Environment Setup Guide

## 1. Uninstall 32-bit Python
1.  Go to **Windows Settings** > **Apps** > **Installed Apps**.
2.  Search for "Python".
3.  Uninstall any version that says "32-bit" (e.g., "Python 3.11.x (32-bit)").

## 2. Install 64-bit Python
1.  Go to the [Python Downloads Page](https://www.python.org/downloads/windows/).
2.  Download the **Windows installer (64-bit)** for the latest stable version (e.g., **Python 3.13** or 3.12).
    *   *Note: Playwright fully supports Python 3.13.*
3.  Run the installer.
4.  **IMPORTANT**: Check the box **"Add python.exe to PATH"** at the bottom of the first screen.
5.  Click **Install Now**.

## 3. Reset Your Project
Open your terminal (PowerShell or Command Prompt) in this project folder (`d:\AntiGravity_Projects\ai_playwright_automation_blueprint`) and run these commands one by one:

```powershell
# 1. Delete the old virtual environment
Remove-Item -Recurse -Force .venv

# 2. Create a new virtual environment (using the new 64-bit Python)
python -m venv .venv

# 3. Activate the environment
.venv\Scripts\activate

# 4. Upgrade pip
python -m pip install --upgrade pip

# 5. Install dependencies (including Playwright)
pip install -r requirements.txt

# 6. Install Playwright browsers
playwright install
```

## 4. Verify Installation
Run this command to check if everything is correct:
```powershell
python -c "import sys; print('64-bit:', sys.maxsize > 2**32); import playwright; print('Playwright installed!')"
```
It should print:
```
64-bit: True
Playwright installed!
```

## 5. Run the Automation
Now you can run the full tool with the browser visible:
```powershell
python main.py --url https://opensource-demo.orangehrmlive.com/web/index.php/auth/login --username Admin --password admin123 --headed
```
