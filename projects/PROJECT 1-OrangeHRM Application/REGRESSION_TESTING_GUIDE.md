# OrangeHRM Regression Testing Guide

## Overview
This project contains **7 dedicated regression test suites** for comprehensive testing of the OrangeHRM application.

## Regression Suites

### Regression 1: Authentication & Core Navigation
**File**: `tests/regression/regression_1_auth_navigation.py`  
**Marker**: `@pytest.mark.regression_auth`  
**Tests**: Login validation, logout, menu navigation, user dropdown, dashboard widgets

### Regression 2: Admin Module Operations
**File**: `tests/regression/regression_2_admin_operations.py`  
**Marker**: `@pytest.mark.regression_admin`  
**Tests**: User management, search users, job titles, organization structure, reset filters

### Regression 3: PIM Employee Management
**File**: `tests/regression/regression_3_pim_employee_mgmt.py`  
**Marker**: `@pytest.mark.regression_pim`  
**Tests**: Add employee, search employee, employee list, PIM reports, configuration

### Regression 4: Leave Management
**File**: `tests/regression/regression_4_leave_management.py`  
**Marker**: `@pytest.mark.regression_leave`  
**Tests**: Leave list, apply leave, my leave, entitlements, leave reports, leave types

### Regression 5: Time & Attendance
**File**: `tests/regression/regression_5_time_attendance.py`  
**Marker**: `@pytest.mark.regression_time`  
**Tests**: Timesheets, attendance records, project reports, employee reports, project info

### Regression 6: Recruitment
**File**: `tests/regression/regression_6_recruitment.py`  
**Marker**: `@pytest.mark.regression_recruitment`  
**Tests**: Candidates list, add candidate, job vacancies, candidate search

### Regression 7: Performance, Directory & Buzz
**File**: `tests/regression/regression_7_performance_directory.py`  
**Marker**: `@pytest.mark.regression_performance`  
**Tests**: Performance reviews, directory search, buzz posts, my info, dashboard

## Execution Methods

### Method 1: Interactive Script (Recommended)
```powershell
cd "projects/PROJECT 1-OrangeHRM Application"
python run_regression.py
```
This provides a menu to select individual or consolidated suites.

### Method 2: Command Line - Individual Suite
```powershell
# Run specific regression suite
pytest tests/regression/regression_1_auth_navigation.py -v

# Run in headed mode
$env:HEADED = "true"
pytest tests/regression/regression_1_auth_navigation.py -v
```

### Method 3: Command Line - All Regression Suites
```powershell
# Run all regression tests
pytest tests/regression/ -v

# Run with marker
pytest -m regression -v

# Run in headed mode
$env:HEADED = "true"
pytest tests/regression/ -v
```

### Method 4: Run by Marker
```powershell
# Run only authentication tests
pytest -m regression_auth -v

# Run only admin tests
pytest -m regression_admin -v

# Run only PIM tests
pytest -m regression_pim -v
```

### Method 5: Script with Arguments
```powershell
# Run all suites
python run_regression.py all

# Run all suites in headed mode
python run_regression.py all --headed

# Run specific suite
python run_regression.py regression_1_auth_navigation --headed
```

## Reports
All test executions generate HTML reports in the `reports/` directory with timestamps.

## Test Structure
- Each test includes 3-second waits for visibility in headed mode
- All tests use proper Playwright assertions with `expect()`
- Tests are organized by module and functionality
- Each suite can be run independently or as part of consolidated execution
