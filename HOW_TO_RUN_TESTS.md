# How to Run Tests - AI Playwright Automation Blueprint

## ✅ Correct Commands

### Option 1: Run Tests in Headless Mode (Default - Faster)
```powershell
# Activate virtual environment first
.\.venv\Scripts\activate.ps1

# Run all tests in a project
pytest "projects/PROJECT 7- OrangeHRM/tests/" -v

# Run specific test file
pytest "projects/PROJECT 7- OrangeHRM/tests/test_workflows.py" -v

# Run specific test
pytest "projects/PROJECT 7- OrangeHRM/tests/test_workflows.py::test_search_admin_user" -v
```

### Option 2: Run Tests in Headed Mode (Browser Visible)
```powershell
# Activate virtual environment
.\.venv\Scripts\activate.ps1

# Set environment variable for headed mode
$env:HEADED = "true"

# Run tests
pytest "projects/PROJECT 7- OrangeHRM/tests/" -v

# Or run specific test
pytest "projects/PROJECT 7- OrangeHRM/tests/test_workflows.py::test_add_employee" -v
```

### Option 3: Use the Test Runner Script
```powershell
# Run in headless mode
.\run_tests.ps1 -Project "PROJECT 7- OrangeHRM" -Verbose

# Run in headed mode (browser visible)
.\run_tests.ps1 -Project "PROJECT 7- OrangeHRM" -Headed -Verbose

# Run specific test in headed mode
.\run_tests.ps1 -Project "PROJECT 7- OrangeHRM" -Test "test_search_admin_user" -Headed -Verbose
```

## ❌ Common Errors and Fixes

### Error: `unrecognized arguments: --headed`
**Problem**: `--headed` is not a standard pytest argument

**Solution**: Use environment variable instead:
```powershell
$env:HEADED = "true"
pytest "projects/PROJECT 7- OrangeHRM/tests/" -v
```

### Error: `FileNotFoundError: state.json`
**Problem**: Authentication state file is missing

**Solution**: Generate it first:
```powershell
python generate_auth_state.py
# Then copy to your project
Copy-Item "projects/PROJECT 1- OrangeHRM/tests/state.json" -Destination "projects/PROJECT 7- OrangeHRM/tests/state.json"
```

### Error: `ModuleNotFoundError: No module named 'playwright'`
**Problem**: Playwright not installed or venv not activated

**Solution**:
```powershell
# Activate venv
.\.venv\Scripts\activate.ps1

# Install dependencies
pip install -r requirements.txt
python -m playwright install chromium
```

## 📊 Understanding Test Output

### Successful Test Run:
```
============================= test session starts =============================
collected 2 items

test_workflows.py::test_add_employee PASSED                              [ 50%]
test_workflows.py::test_search_admin_user PASSED                         [100%]

============================== 2 passed in 15.23s ==============================
```

### Failed Test Run:
```
============================= test session starts =============================
collected 2 items

test_workflows.py::test_add_employee FAILED                              [ 50%]
test_workflows.py::test_search_admin_user PASSED                         [100%]

============================== 1 failed, 1 passed in 15.23s ====================
```

## 🚀 Quick Start Commands

### 1. First Time Setup:
```powershell
# Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\activate.ps1

# Install all dependencies
pip install -r requirements.txt

# Install Playwright browsers
python -m playwright install chromium

# Generate authentication state
python generate_auth_state.py
```

### 2. Run Full Automation (Scan + Generate + Execute):
```powershell
.\.venv\Scripts\activate.ps1

python main.py --url https://opensource-demo.orangehrmlive.com/web/index.php/auth/login \
  --username Admin \
  --password admin123 \
  --depth 2 \
  --scan-type basic
```

### 3. Run Generated Tests:
```powershell
.\.venv\Scripts\activate.ps1

# Headless mode (faster)
pytest "projects/PROJECT 7- OrangeHRM/tests/" -v

# Headed mode (see browser)
$env:HEADED = "true"
pytest "projects/PROJECT 7- OrangeHRM/tests/" -v
```

## 🎯 Pro Tips

1. **Always activate venv first**: `.\.venv\Scripts\activate.ps1`
2. **Use `-v` for verbose output**: Shows test names and results clearly
3. **Use `-s` to see print statements**: Helpful for debugging
4. **Use `--tb=short` for shorter tracebacks**: Easier to read errors
5. **Run specific tests during development**: Faster iteration

### Example with all options:
```powershell
$env:HEADED = "true"
pytest "projects/PROJECT 7- OrangeHRM/tests/test_workflows.py::test_add_employee" -v -s --tb=short
```

## 📝 Test Organization

```
projects/PROJECT 7- OrangeHRM/
├── tests/
│   ├── conftest.py          # Pytest configuration (fixtures, browser setup)
│   ├── state.json           # Authentication session state
│   └── test_workflows.py    # Workflow-based tests
├── pages/                   # Page Object Model classes
└── dashboard/               # Test reports and logs
```

## 🔧 Customization

### To run tests with different browsers:
```powershell
pytest "projects/PROJECT 7- OrangeHRM/tests/" --browser chromium
pytest "projects/PROJECT 7- OrangeHRM/tests/" --browser firefox
pytest "projects/PROJECT 7- OrangeHRM/tests/" --browser webkit
```

### To run tests in parallel (requires pytest-xdist):
```powershell
pip install pytest-xdist
pytest "projects/PROJECT 7- OrangeHRM/tests/" -n auto
```

---

**Need Help?** Check the [test_execution_summary.md](file:///C:/Users/Akash/.gemini/antigravity/brain/ea21554a-6350-4eb8-8467-1792da45edb4/test_execution_summary.md) for more details!
