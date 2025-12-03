# Allure Reporting Guide

## Overview
The regression testing framework now includes **Allure reporting** for beautiful, interactive test reports with detailed execution information.

## Features
- 📊 **Interactive HTML reports** with charts and graphs
- 📈 **Test execution trends** over time
- 🔍 **Detailed test steps** and screenshots
- 📝 **Test categorization** by features and stories
- ⚡ **Performance metrics** and timing information
- 🎯 **Severity levels** for test prioritization

## Installation

### Install allure-pytest (Already Done)
```powershell
pip install allure-pytest
```

### Install Allure Command-Line Tool

#### Windows (using Scoop)
```powershell
scoop install allure
```

#### macOS (using Homebrew)
```bash
brew install allure
```

#### Manual Installation
Download from: https://docs.qameta.io/allure/#_installing_a_commandline

## Usage

### Automatic Report Generation
When you run tests using `run_regression.py`, Allure reports are automatically generated:

```powershell
cd "projects/PROJECT 1-OrangeHRM Application"
python run_regression.py
```

After test execution:
1. Allure results are saved to `reports/allure-results/`
2. Allure report is generated to `reports/allure-report-{suite_name}/`
3. You'll be prompted to serve the report in your browser

### Manual Report Generation

#### Generate Report
```powershell
allure generate reports/allure-results -o reports/allure-report --clean
```

#### Serve Report
```powershell
allure serve reports/allure-results -p 4040
```

This will:
- Generate the report
- Start a local web server
- Open the report in your default browser at `http://localhost:4040`

## Report Structure

### Overview Page
- Total tests executed
- Pass/Fail statistics
- Test duration
- Execution trends

### Suites Page
- Tests organized by regression suite
- Suite-level statistics
- Test hierarchy

### Graphs Page
- Status breakdown
- Severity distribution
- Duration charts
- Timeline

### Timeline Page
- Test execution timeline
- Parallel execution visualization
- Duration analysis

## Allure Decorators in Tests

Tests can include Allure decorators for enhanced reporting:

```python
import allure

@allure.feature("Authentication")
@allure.story("User Login")
@allure.title("Test successful login")
@allure.severity(allure.severity_level.CRITICAL)
def test_login(page):
    with allure.step("Navigate to login page"):
        page.goto("...")
    
    with allure.step("Enter credentials"):
        page.fill("username", "Admin")
    
    with allure.step("Verify successful login"):
        assert page.url.contains("dashboard")
```

## Report Locations

After running tests, reports are saved to:
- **Allure Results**: `reports/allure-results/`
- **Allure Report**: `reports/allure-report-{suite_name}/`
- **HTML Report**: `reports/{suite_name}_report_{timestamp}.html`

## Tips

1. **Clean Results**: Use `--clean` flag to remove old results before generating new reports
2. **Custom Port**: Use `-p` flag to specify custom port for Allure server
3. **History**: Allure maintains test execution history for trend analysis
4. **Screenshots**: Attach screenshots to failed tests for better debugging

## Example Workflow

```powershell
# Run regression suite
python run_regression.py

# Select suite (e.g., option 1)
# Tests execute...

# Allure report is automatically generated
# Choose 'y' to serve report in browser

# View interactive report at http://localhost:4040
```
