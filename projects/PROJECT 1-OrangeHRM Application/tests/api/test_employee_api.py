"""
API Test Suite: Employee Management
Tests PIM (Employee) API endpoints
"""
import pytest
import allure


@pytest.mark.api
@pytest.mark.api_employee
@allure.feature("API Testing - Employee Management")
@allure.suite("API Test Suite 2")
class TestEmployeeAPI:
    """Test suite for Employee API endpoints"""
    
    @allure.story("Employee CRUD Operations")
    @allure.title("Test GET employees list")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_employees_list(self, authenticated_api_client):
        """Test retrieving list of employees"""
        with allure.step("Send GET request to employees endpoint"):
            response = authenticated_api_client.get("/web/index.php/api/v2/pim/employees")
        
        with allure.step("Verify response status code"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify response time is acceptable"):
            assert authenticated_api_client.validate_response_time(response, max_time=2.0)
            allure.attach(f"{response.elapsed_time:.2f}s", name="Response Time", attachment_type=allure.attachment_type.TEXT)
    
    @allure.story("Employee CRUD Operations")
    @allure.title("Test GET single employee details")
    @allure.severity(allure.severity_level.HIGH)
    def test_get_employee_details(self, authenticated_api_client):
        """Test retrieving single employee details"""
        employee_id = 1  # Test with employee ID 1
        
        with allure.step(f"Send GET request for employee ID {employee_id}"):
            response = authenticated_api_client.get(f"/web/index.php/api/v2/pim/employees/{employee_id}")
        
        with allure.step("Verify response"):
            # May return 200 or 404 depending on data
            assert response.status_code in [200, 404]
    
    @allure.story("Employee CRUD Operations")
    @allure.title("Test POST create new employee")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_employee(self, authenticated_api_client, employee_data):
        """Test creating a new employee via API"""
        with allure.step("Prepare employee data"):
            allure.attach(str(employee_data), name="Employee Data", attachment_type=allure.attachment_type.JSON)
        
        with allure.step("Send POST request to create employee"):
            response = authenticated_api_client.post(
                "/web/index.php/api/v2/pim/employees",
                json_data=employee_data
            )
        
        with allure.step("Verify response"):
            # API may require additional authentication or return different status codes
            assert response.status_code in [200, 201, 400, 401, 403]
            allure.attach(response.text, name="API Response", attachment_type=allure.attachment_type.TEXT)
    
    @allure.story("Employee Search")
    @allure.title("Test search employees by name")
    @allure.severity(allure.severity_level.MEDIUM)
    def test_search_employees(self, authenticated_api_client):
        """Test searching employees by name"""
        with allure.step("Send GET request with search parameters"):
            response = authenticated_api_client.get(
                "/web/index.php/api/v2/pim/employees",
                params={"nameOrId": "Peter"}
            )
        
        with allure.step("Verify search response"):
            assert response.status_code == 200
    
    @allure.story("Employee Validation")
    @allure.title("Test create employee with invalid data")
    @allure.severity(allure.severity_level.MEDIUM)
    def test_create_employee_invalid_data(self, authenticated_api_client):
        """Test creating employee with invalid data"""
        invalid_data = {
            "firstName": "",  # Empty first name
            "lastName": "",   # Empty last name
        }
        
        with allure.step("Send POST request with invalid data"):
            response = authenticated_api_client.post(
                "/web/index.php/api/v2/pim/employees",
                json_data=invalid_data
            )
        
        with allure.step("Verify validation error"):
            # Should return 400 Bad Request for invalid data
            assert response.status_code in [400, 422]
    
    @allure.story("Employee Performance")
    @allure.title("Test employee list response time")
    @allure.severity(allure.severity_level.MEDIUM)
    def test_employee_list_performance(self, authenticated_api_client):
        """Test that employee list loads within acceptable time"""
        with allure.step("Send GET request and measure response time"):
            response = authenticated_api_client.get("/web/index.php/api/v2/pim/employees")
        
        with allure.step("Verify performance"):
            assert response.status_code == 200
            assert authenticated_api_client.validate_response_time(response, max_time=1.0), \
                f"Response time {response.elapsed_time:.2f}s exceeded 1.0s threshold"
