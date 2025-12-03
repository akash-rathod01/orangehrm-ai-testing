# How to Run Tests Locally

Here are the scripts to run the OrangeHRM automation suite on your machine.

## 🚀 Quick Start

**Just double-click or run this script in PowerShell:**

```powershell
.\run_tests.ps1
```

This script will automatically:
1.  Activate the Python virtual environment.
2.  Enable **HEADED mode** (so you can see the browser).
3.  Run all tests with the enhanced 3-second waits.
4.  **Launch the Allure Report Dashboard** (Premium UI) automatically.

## 🔧 Manual Execution

If you prefer to run commands manually:

```powershell
# 1. Activate venv
.\.venv\Scripts\activate.ps1

# 2. Enable Headed Mode
$env:HEADED = "true"

# 3. Run Tests with Allure
pytest "projects/PROJECT 1-OrangeHRM Application/tests/" -v --alluredir="allure-results"

# 4. View Report
npx -y allure-commandline serve allure-results
```

## 📂 Project Structure

- **Tests**: `projects/PROJECT 1-OrangeHRM Application/tests/`
- **Reports**: `projects/PROJECT 1-OrangeHRM Application/dashboard/report.html`
- **Workflows**: `workflows.json` (Edit this to add/change test steps)
