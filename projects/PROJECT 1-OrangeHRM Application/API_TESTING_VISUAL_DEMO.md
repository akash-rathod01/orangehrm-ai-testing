# API Testing Visual Demonstration

## 🎯 What is API Testing?

API testing validates the **backend logic** of your application by sending HTTP requests directly to the server, bypassing the user interface.

```
Traditional UI Testing:
User → Browser → UI → API → Database
         ↑________________↓
         (What UI tests validate)

API Testing:
Test → API → Database
  ↑_________↓
  (What API tests validate)
```

---

## 📊 How API Testing Works - Visual Flow

### Step 1: Authentication
```
┌─────────────┐
│  Test Code  │
└──────┬──────┘
       │ 1. Send Login Request
       ↓
┌─────────────────────────────────┐
│  POST /api/v2/auth/login        │
│  Body: {                        │
│    username: "Admin",           │
│    password: "admin123"         │
│  }                              │
└──────┬──────────────────────────┘
       │ 2. Server Validates
       ↓
┌─────────────────────────────────┐
│  Response: 200 OK               │
│  Cookies: session_id=xyz123     │
└──────┬──────────────────────────┘
       │ 3. Store Session
       ↓
┌─────────────┐
│ Authenticated│
│   Client    │
└─────────────┘
```

### Step 2: Make API Request
```
┌─────────────┐
│Authenticated│
│   Client    │
└──────┬──────┘
       │ 1. GET Request
       ↓
┌─────────────────────────────────┐
│  GET /api/v2/pim/employees      │
│  Headers:                       │
│    Cookie: session_id=xyz123    │
└──────┬──────────────────────────┘
       │ 2. Server Processes
       ↓
┌─────────────────────────────────┐
│  Response: 200 OK               │
│  Body: {                        │
│    data: [                      │
│      {id: 1, name: "John"},     │
│      {id: 2, name: "Jane"}      │
│    ]                            │
│  }                              │
└──────┬──────────────────────────┘
       │ 3. Validate Response
       ↓
┌─────────────┐
│ ✅ Test Pass│
└─────────────┘
```

---

## 🔍 Real Example: Employee API Test

### Test Code
```python
def test_get_employees_list(authenticated_api_client):
    """Test retrieving list of employees"""
    
    # Step 1: Send GET request
    response = authenticated_api_client.get("/web/index.php/api/v2/pim/employees")
    
    # Step 2: Validate status code
    assert response.status_code == 200
    
    # Step 3: Validate response time
    assert response.elapsed_time < 2.0  # Must respond in < 2 seconds
```

### What Happens Behind the Scenes

```
┌──────────────────────────────────────────────────────────┐
│ 1. Test Execution Starts                                 │
└──────────────────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────────────────┐
│ 2. HTTP GET Request Sent                                 │
│    URL: https://opensource-demo.orangehrmlive.com/       │
│         web/index.php/api/v2/pim/employees               │
│    Method: GET                                           │
│    Headers: Cookie, Accept, User-Agent                   │
└──────────────────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────────────────┐
│ 3. Server Processes Request                              │
│    - Validates session cookie                            │
│    - Checks user permissions                             │
│    - Queries database for employees                      │
│    - Formats response as JSON                            │
└──────────────────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────────────────┐
│ 4. HTTP Response Received                                │
│    Status: 200 OK                                        │
│    Time: 0.45 seconds                                    │
│    Body: {"data": [...], "meta": {...}}                  │
└──────────────────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────────────────┐
│ 5. Assertions Validated                                  │
│    ✅ Status code is 200                                 │
│    ✅ Response time is 0.45s (< 2.0s)                    │
└──────────────────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────────────────┐
│ 6. Test Result: PASSED ✅                                │
└──────────────────────────────────────────────────────────┘
```

---

## 📈 API Testing vs UI Testing Comparison

### Scenario: Add New Employee

#### UI Testing Approach
```
┌─────────────────────────────────────────────────────────┐
│ 1. Open Browser                          Time: 2s       │
│ 2. Navigate to Login Page                Time: 1s       │
│ 3. Fill Username                          Time: 0.5s    │
│ 4. Fill Password                          Time: 0.5s    │
│ 5. Click Login Button                     Time: 1s      │
│ 6. Wait for Dashboard                     Time: 2s      │
│ 7. Click PIM Menu                         Time: 1s      │
│ 8. Click Add Employee                     Time: 1s      │
│ 9. Fill First Name                        Time: 0.5s    │
│ 10. Fill Last Name                        Time: 0.5s    │
│ 11. Click Save                            Time: 1s      │
│ 12. Wait for Success Message              Time: 2s      │
│                                                          │
│ Total Time: ~13 seconds                                 │
└─────────────────────────────────────────────────────────┘
```

#### API Testing Approach
```
┌─────────────────────────────────────────────────────────┐
│ 1. Authenticate (cached session)          Time: 0.1s    │
│ 2. POST /api/v2/pim/employees             Time: 0.3s    │
│    Body: {firstName: "John", lastName: "Doe"}           │
│ 3. Validate Response                      Time: 0.1s    │
│                                                          │
│ Total Time: ~0.5 seconds                                │
│                                                          │
│ Speed Improvement: 26x FASTER! ⚡                        │
└─────────────────────────────────────────────────────────┘
```

---

## 🎨 Visual Test Execution Flow

### Running API Tests

```
┌─────────────────────────────────────────────────────────┐
│ Command: pytest tests/api/ -v                           │
└─────────────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────────────┐
│ Pytest Discovers Tests                                  │
│ ├── test_auth_api.py (4 tests)                          │
│ ├── test_employee_api.py (7 tests)                      │
│ ├── test_leave_api.py (5 tests)                         │
│ └── test_admin_api.py (3 tests)                         │
└─────────────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────────────┐
│ Session Setup (conftest.py)                             │
│ ├── Create API Client                                   │
│ ├── Authenticate Once                                   │
│ └── Share Session Across Tests                          │
└─────────────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────────────┐
│ Execute Tests in Parallel (Optional)                    │
│                                                          │
│ Thread 1: test_auth_api.py        ⚡                     │
│ Thread 2: test_employee_api.py    ⚡                     │
│ Thread 3: test_leave_api.py       ⚡                     │
│ Thread 4: test_admin_api.py       ⚡                     │
└─────────────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────────────┐
│ Generate Reports                                        │
│ ├── HTML Report (pytest-html)                           │
│ ├── Allure Results                                      │
│ └── Console Output                                      │
└─────────────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────────────┐
│ Results Summary                                         │
│ ✅ Passed: 18                                           │
│ ❌ Failed: 1                                            │
│ ⏭️  Skipped: 0                                          │
│ ⏱️  Duration: 12.5 seconds                              │
└─────────────────────────────────────────────────────────┘
```

---

## 🔬 Detailed Test Anatomy

### Example: Create Employee Test

```python
@allure.story("Employee CRUD Operations")
@allure.title("Test POST create new employee")
def test_create_employee(authenticated_api_client, employee_data):
    """Test creating a new employee via API"""
    
    # STEP 1: Prepare Data
    # employee_data = {
    #     "firstName": "Test20241203",
    #     "lastName": "User20241203",
    #     "employeeId": "EMP20241203"
    # }
    
    # STEP 2: Send POST Request
    response = authenticated_api_client.post(
        "/web/index.php/api/v2/pim/employees",
        json_data=employee_data
    )
    
    # STEP 3: Validate Response
    assert response.status_code in [200, 201]  # Success codes
    assert response.elapsed_time < 2.0          # Performance check
    
    # STEP 4: Validate Response Data (if 200/201)
    if response.status_code in [200, 201]:
        data = response.json()
        assert "data" in data
        assert data["data"]["firstName"] == employee_data["firstName"]
```

### Visual Breakdown

```
┌────────────────────────────────────────────────────────────┐
│ Test Function Called                                       │
└────────────────────────────────────────────────────────────┘
         │
         ├─→ Fixture: authenticated_api_client
         │   └─→ Returns: API client with valid session
         │
         ├─→ Fixture: employee_data
         │   └─→ Returns: {"firstName": "Test...", ...}
         │
         ↓
┌────────────────────────────────────────────────────────────┐
│ HTTP Request Construction                                  │
│                                                            │
│ POST /web/index.php/api/v2/pim/employees                  │
│ Headers:                                                   │
│   Content-Type: application/json                          │
│   Cookie: session_id=xyz123                               │
│ Body:                                                      │
│   {                                                        │
│     "firstName": "Test20241203",                          │
│     "lastName": "User20241203",                           │
│     "employeeId": "EMP20241203"                           │
│   }                                                        │
└────────────────────────────────────────────────────────────┘
         ↓
┌────────────────────────────────────────────────────────────┐
│ Server Processing                                          │
│ 1. Validate session ✅                                     │
│ 2. Validate request data ✅                                │
│ 3. Check user permissions ✅                               │
│ 4. Insert into database ✅                                 │
│ 5. Return employee object ✅                               │
└────────────────────────────────────────────────────────────┘
         ↓
┌────────────────────────────────────────────────────────────┐
│ HTTP Response                                              │
│                                                            │
│ Status: 201 Created                                        │
│ Time: 0.35 seconds                                         │
│ Body:                                                      │
│   {                                                        │
│     "data": {                                              │
│       "empNumber": 123,                                    │
│       "firstName": "Test20241203",                        │
│       "lastName": "User20241203",                         │
│       "employeeId": "EMP20241203"                         │
│     }                                                      │
│   }                                                        │
└────────────────────────────────────────────────────────────┘
         ↓
┌────────────────────────────────────────────────────────────┐
│ Assertions                                                 │
│ ✅ Status code is 201 (Created)                           │
│ ✅ Response time is 0.35s (< 2.0s)                        │
│ ✅ Response contains "data" key                           │
│ ✅ firstName matches request                              │
└────────────────────────────────────────────────────────────┘
         ↓
┌────────────────────────────────────────────────────────────┐
│ Test Result: PASSED ✅                                     │
│ Allure Report: Step details recorded                      │
└────────────────────────────────────────────────────────────┘
```

---

## 📊 Test Results Visualization

### Console Output
```
tests/api/test_employee_api.py::TestEmployeeAPI::test_get_employees_list PASSED [14%]
tests/api/test_employee_api.py::TestEmployeeAPI::test_get_employee_details PASSED [28%]
tests/api/test_employee_api.py::TestEmployeeAPI::test_create_employee PASSED [42%]
tests/api/test_employee_api.py::TestEmployeeAPI::test_search_employees PASSED [57%]
tests/api/test_employee_api.py::TestEmployeeAPI::test_create_employee_invalid_data PASSED [71%]
tests/api/test_employee_api.py::TestEmployeeAPI::test_employee_list_performance PASSED [85%]

==================== 7 passed in 3.24s ====================
```

### Allure Report Structure
```
📊 Allure Report
├── 📈 Overview
│   ├── Total: 20 tests
│   ├── Passed: 18 (90%)
│   ├── Failed: 2 (10%)
│   └── Duration: 12.5s
│
├── 🎯 Suites
│   ├── API Suite 1: Authentication (4 tests)
│   ├── API Suite 2: Employee (7 tests)
│   ├── API Suite 3: Leave (5 tests)
│   └── API Suite 4: Admin (3 tests)
│
├── 📊 Graphs
│   ├── Status Distribution (Pie Chart)
│   ├── Severity Distribution (Bar Chart)
│   └── Duration Trend (Line Chart)
│
└── ⏱️ Timeline
    └── Test execution sequence with timing
```

---

## 🎯 Key Advantages of API Testing

### 1. Speed Comparison
```
┌─────────────────────────────────────────────┐
│ Test Type    │ Time per Test │ 100 Tests   │
├─────────────────────────────────────────────┤
│ UI Testing   │ ~10 seconds   │ ~17 minutes │
│ API Testing  │ ~0.5 seconds  │ ~1 minute   │
│                                             │
│ Speed Gain: 20x FASTER ⚡                   │
└─────────────────────────────────────────────┘
```

### 2. Reliability
```
UI Testing:
Browser → Network → UI Rendering → JavaScript → API
  ↓         ↓           ↓              ↓         ↓
 Flaky    Flaky      Flaky          Flaky    Stable

API Testing:
Test → API
  ↓      ↓
Stable Stable

Flakiness Reduction: 80% more stable
```

### 3. Coverage
```
┌──────────────────────────────────────────────────────┐
│ What Can Be Tested                                   │
├──────────────────────────────────────────────────────┤
│ ✅ Business Logic Validation                         │
│ ✅ Data Integrity                                    │
│ ✅ Error Handling                                    │
│ ✅ Performance (Response Time)                       │
│ ✅ Security (Authentication/Authorization)           │
│ ✅ API Contract Validation                           │
│ ✅ Load Testing (Concurrent Requests)                │
└──────────────────────────────────────────────────────┘
```

---

## 🚀 Running Your First API Test

### Step-by-Step Guide

```
Step 1: Navigate to Project
┌─────────────────────────────────────────┐
│ cd "projects/PROJECT 1-OrangeHRM        │
│     Application"                        │
└─────────────────────────────────────────┘

Step 2: Run Single Test
┌─────────────────────────────────────────┐
│ pytest tests/api/test_auth_api.py -v   │
└─────────────────────────────────────────┘

Step 3: Watch Output
┌─────────────────────────────────────────┐
│ test_valid_authentication PASSED ✅     │
│ test_invalid_authentication PASSED ✅   │
│ test_session_persistence PASSED ✅      │
│ test_empty_credentials PASSED ✅        │
│                                         │
│ 4 passed in 2.1s                        │
└─────────────────────────────────────────┘

Step 4: View Allure Report (Optional)
┌─────────────────────────────────────────┐
│ allure serve reports/allure-results     │
└─────────────────────────────────────────┘
```

---

## 📝 Summary

### API Testing Flow
```
1. Setup (Once)
   └─→ Authenticate & Get Session

2. Test Execution (Fast Loop)
   ├─→ Send HTTP Request
   ├─→ Receive Response
   ├─→ Validate Status Code
   ├─→ Validate Response Time
   ├─→ Validate Response Data
   └─→ Record Results

3. Reporting
   ├─→ Console Output
   ├─→ HTML Report
   └─→ Allure Interactive Report
```

### Why Use API Testing?
- ⚡ **20x Faster** than UI tests
- 🎯 **More Reliable** - No browser flakiness
- 🔍 **Better Coverage** - Test business logic directly
- 💰 **Cost Effective** - Run more tests in less time
- 🔄 **CI/CD Friendly** - Quick feedback loops

---

**Your API testing suite is ready to use! 🚀**

Run `python run_regression.py` and select option **15** to see it in action!
