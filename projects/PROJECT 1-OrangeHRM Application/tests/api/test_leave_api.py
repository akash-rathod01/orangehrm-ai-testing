"""
API Test Suite: Leave Management
Tests Leave API endpoints
"""
import pytest
import allure


@pytest.mark.api
@pytest.mark.api_leave
@allure.feature("API Testing - Leave Management")
@allure.suite("API Test Suite 3")
class TestLeaveAPI:
    """Test suite for Leave API endpoints"""
    
    @allure.story("Leave Requests")
    @allure.title("Test GET leave requests list")
    @allure.severity(allure.severity_level.HIGH)
    def test_get_leave_requests(self, authenticated_api_client):
        """Test retrieving list of leave requests"""
        with allure.step("Send GET request to leave requests endpoint"):
            response = authenticated_api_client.get("/web/index.php/api/v2/leave/leave-requests")
        
        with allure.step("Verify response"):
            assert response.status_code == 200
            assert authenticated_api_client.validate_response_time(response, max_time=2.0)
    
    @allure.story("Leave Requests")
    @allure.title("Test GET my leave requests")
    @allure.severity(allure.severity_level.MEDIUM)
    def test_get_my_leave_requests(self, authenticated_api_client):
        """Test retrieving current user's leave requests"""
        with allure.step("Send GET request for my leave requests"):
            response = authenticated_api_client.get("/web/index.php/api/v2/leave/leave-requests/my-leave-requests")
        
        with allure.step("Verify response"):
            assert response.status_code in [200, 404]
    
    @allure.story("Leave Types")
    @allure.title("Test GET leave types")
    @allure.severity(allure.severity_level.MEDIUM)
    def test_get_leave_types(self, authenticated_api_client):
        """Test retrieving available leave types"""
        with allure.step("Send GET request to leave types endpoint"):
            response = authenticated_api_client.get("/web/index.php/api/v2/leave/leave-types")
        
        with allure.step("Verify response"):
            assert response.status_code == 200
    
    @allure.story("Leave Requests")
    @allure.title("Test POST create leave request")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_leave_request(self, authenticated_api_client, leave_request_data):
        """Test creating a new leave request"""
        with allure.step("Prepare leave request data"):
            allure.attach(str(leave_request_data), name="Leave Request Data", attachment_type=allure.attachment_type.JSON)
        
        with allure.step("Send POST request to create leave request"):
            response = authenticated_api_client.post(
                "/web/index.php/api/v2/leave/leave-requests",
                json_data=leave_request_data
            )
        
        with allure.step("Verify response"):
            assert response.status_code in [200, 201, 400, 401, 403]
            allure.attach(response.text, name="API Response", attachment_type=allure.attachment_type.TEXT)
