# API Testing Guide for OrangeHRM

## Overview
This guide covers the API testing suite for OrangeHRM, which tests REST APIs directly without going through the UI.

## Why API Testing?

### Benefits
- ⚡ **Faster Execution** - No browser overhead (10x faster than UI tests)
- 🎯 **Precise Testing** - Test business logic directly
- 🔄 **Better for CI/CD** - Lightweight and quick feedback
- 📊 **Data Validation** - Verify data integrity at API level
- 🛡️ **Security Testing** - Test authentication and authorization

### API vs UI Testing
| Aspect | API Testing | UI Testing |
|--------|-------------|------------|
| Speed | Very Fast (< 1s per test) | Slower (3-10s per test) |
| Scope | Backend logic, data | End-to-end user flows |
| Stability | More stable | Can be flaky |
| Coverage | Business logic | User experience |
| Best For | CRUD operations, validation | User journeys, workflows |

## API Test Structure

```
tests/api/
├── __init__.py
├── conftest.py (fixtures)
├── test_auth_api.py (Authentication tests)
├── test_employee_api.py (Employee CRUD)
├── test_leave_api.py (Leave management)
├── test_admin_api.py (Admin operations)
└── helpers/
    ├── api_client.py (HTTP client)
    └── data_generator.py (test data)
```

## API Test Suites

### Suite 1: Authentication API
**File**: `test_auth_api.py`  
**Tests**: 4 test cases  
**Coverage**:
- Valid authentication
- Invalid credentials handling
- Session persistence
- Empty credentials validation

### Suite 2: Employee API
**File**: `test_employee_api.py`  
**Tests**: 7 test cases  
**Coverage**:
- GET employees list
- GET single employee
- POST create employee
- Search employees
- Invalid data validation
- Performance testing

### Suite 3: Leave API
**File**: `test_leave_api.py`  
**Tests**: 5 test cases  
**Coverage**:
- GET leave requests
- GET my leave requests
- GET leave types
- POST create leave request

### Suite 4: Admin API
**File**: `test_admin_api.py`  
**Tests**: 3 test cases  
**Coverage**:
- GET system users
- GET job titles
- Search system users

## Running API Tests

### Method 1: Interactive Script
```powershell
cd "projects/PROJECT 1-OrangeHRM Application"
python run_regression.py
```

Select from menu:
- **11** - Authentication API tests
- **12** - Employee API tests
- **13** - Leave API tests
- **14** - Admin API tests
- **15** - All API tests
- **16** - Everything (UI + API)

### Method 2: Direct pytest Commands

#### Run All API Tests
```powershell
pytest tests/api/ -v -m api
```

#### Run Specific API Suite
```powershell
# Authentication tests
pytest tests/api/test_auth_api.py -v

# Employee tests
pytest tests/api/test_employee_api.py -v

# Leave tests
pytest tests/api/test_leave_api.py -v

# Admin tests
pytest tests/api/test_admin_api.py -v
```

#### Run by Marker
```powershell
# All API tests
pytest -m api -v

# Specific API category
pytest -m api_auth -v
pytest -m api_employee -v
pytest -m api_leave -v
pytest -m api_admin -v
```

### Method 3: With Allure Reporting
```powershell
# Run tests and generate Allure results
pytest tests/api/ -v --alluredir=reports/allure-results

# Generate and serve Allure report
allure serve reports/allure-results
```

## API Client Usage

### Basic Usage
```python
from tests.api.helpers.api_client import OrangeHRMAPIClient

# Create client
client = OrangeHRMAPIClient()

# Authenticate
client.authenticate(username="Admin", password="admin123")

# Make requests
response = client.get("/api/v2/pim/employees")
assert response.status_code == 200
```

### Available Methods
```python
# GET request
response = client.get("/api/v2/pim/employees", params={"name": "John"})

# POST request
response = client.post("/api/v2/pim/employees", json_data=employee_data)

# PUT request
response = client.put("/api/v2/pim/employees/1", json_data=updated_data)

# PATCH request
response = client.patch("/api/v2/pim/employees/1", json_data=partial_data)

# DELETE request
response = client.delete("/api/v2/pim/employees/1")
```

### Validation Helpers
```python
# Validate status code
assert client.validate_status_code(response, 200)

# Validate response time
assert client.validate_response_time(response, max_time=0.5)

# Validate JSON schema
schema = {
    "type": "object",
    "properties": {
        "data": {"type": "array"}
    }
}
assert client.validate_json_schema(response, schema)

# Get JSON safely
data = client.get_json(response)
```

## Test Data Generation

### Using Data Generator
```python
from tests.api.helpers.data_generator import TestDataGenerator

generator = TestDataGenerator()

# Generate employee data
employee = generator.generate_employee_data()
# Returns: {"firstName": "Test20241203", "lastName": "User20241203", ...}

# Generate leave request
leave = generator.generate_leave_request_data()

# Generate user data
user = generator.generate_user_data()

# Generate candidate data
candidate = generator.generate_candidate_data()

# Generate random data
email = generator.generate_random_email()
random_str = generator.generate_random_string(length=10)
```

## Writing New API Tests

### Test Template
```python
import pytest
import allure

@pytest.mark.api
@pytest.mark.api_custom
@allure.feature("API Testing - Custom Feature")
@allure.suite("API Test Suite X")
class TestCustomAPI:
    """Test suite for custom API endpoints"""
    
    @allure.story("Custom Operation")
    @allure.title("Test custom API endpoint")
    @allure.severity(allure.severity_level.HIGH)
    def test_custom_endpoint(self, authenticated_api_client):
        """Test description"""
        with allure.step("Send request"):
            response = authenticated_api_client.get("/api/v2/custom/endpoint")
        
        with allure.step("Verify response"):
            assert response.status_code == 200
            assert authenticated_api_client.validate_response_time(response, max_time=1.0)
```

### Best Practices
1. ✅ **Use Fixtures** - Leverage `authenticated_api_client` fixture
2. ✅ **Add Allure Steps** - Wrap actions in `with allure.step()`
3. ✅ **Validate Response Time** - Check performance
4. ✅ **Use Markers** - Tag tests with `@pytest.mark.api`
5. ✅ **Generate Test Data** - Use `TestDataGenerator`
6. ✅ **Clean Up** - Delete test data after tests
7. ✅ **Assert Properly** - Check status codes and data

## API Test Markers

Available markers for filtering:
- `@pytest.mark.api` - All API tests
- `@pytest.mark.api_auth` - Authentication tests
- `@pytest.mark.api_employee` - Employee tests
- `@pytest.mark.api_leave` - Leave tests
- `@pytest.mark.api_admin` - Admin tests

## Performance Testing

### Response Time Validation
```python
def test_api_performance(authenticated_api_client):
    response = authenticated_api_client.get("/api/v2/pim/employees")
    
    # Assert response time < 500ms
    assert authenticated_api_client.validate_response_time(response, max_time=0.5)
    
    # Log actual time
    print(f"Response time: {response.elapsed_time:.3f}s")
```

### Load Testing (Future Enhancement)
```python
# Using pytest-xdist for parallel execution
pytest tests/api/ -n 4  # Run with 4 workers
```

## Troubleshooting

### Common Issues

#### 1. Authentication Fails
**Problem**: `Authentication failed: 401`  
**Solution**: Check credentials in `conftest.py`

#### 2. Connection Error
**Problem**: `ConnectionError: Failed to establish connection`  
**Solution**: Verify OrangeHRM is accessible

#### 3. Timeout
**Problem**: `TimeoutError: Request timed out`  
**Solution**: Increase timeout or check network

#### 4. JSON Decode Error
**Problem**: `JSONDecodeError: Expecting value`  
**Solution**: API returned non-JSON response (check status code)

## Integration with CI/CD

### GitHub Actions Example
```yaml
name: API Tests

on: [push, pull_request]

jobs:
  api-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run API Tests
        run: |
          pytest tests/api/ -v --alluredir=allure-results
      - name: Generate Allure Report
        if: always()
        run: |
          allure generate allure-results -o allure-report
```

## Reporting

### HTML Reports
Generated automatically in `reports/` directory:
- `{suite_name}_report_{timestamp}.html`

### Allure Reports
Interactive reports with:
- Test execution timeline
- Request/response details
- Performance metrics
- Trend analysis

## Next Steps

1. **Expand Coverage** - Add more API endpoints
2. **Add Contract Testing** - Validate API contracts
3. **Security Testing** - Test authentication edge cases
4. **Performance Benchmarks** - Set SLAs for APIs
5. **Mock Servers** - Test against mock APIs

## Summary

The API testing suite provides:
- ✅ **20+ API test cases** across 4 suites
- ✅ **Fast execution** (< 30 seconds for all tests)
- ✅ **Comprehensive coverage** of CRUD operations
- ✅ **Performance validation** built-in
- ✅ **Allure reporting** integration
- ✅ **Easy to extend** with new tests

Use API tests for quick feedback on backend logic and UI tests for end-to-end user journeys!
