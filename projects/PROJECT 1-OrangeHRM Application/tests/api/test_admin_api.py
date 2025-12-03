"""
API Test Suite: Admin Operations
Tests Admin API endpoints
"""
import pytest
import allure


@pytest.mark.api
@pytest.mark.api_admin
@allure.feature("API Testing - Admin Operations")
@allure.suite("API Test Suite 4")
class TestAdminAPI:
    """Test suite for Admin API endpoints"""
    
    @allure.story("User Management")
    @allure.title("Test GET system users list")
    @allure.severity(allure.severity_level.HIGH)
    def test_get_system_users(self, authenticated_api_client):
        """Test retrieving list of system users"""
        with allure.step("Send GET request to system users endpoint"):
            response = authenticated_api_client.get("/web/index.php/api/v2/admin/users")
        
        with allure.step("Verify response"):
            assert response.status_code == 200
            assert authenticated_api_client.validate_response_time(response, max_time=2.0)
    
    @allure.story("Job Titles")
    @allure.title("Test GET job titles list")
    @allure.severity(allure.severity_level.MEDIUM)
    def test_get_job_titles(self, authenticated_api_client):
        """Test retrieving list of job titles"""
        with allure.step("Send GET request to job titles endpoint"):
            response = authenticated_api_client.get("/web/index.php/api/v2/admin/job-titles")
        
        with allure.step("Verify response"):
            assert response.status_code == 200
    
    @allure.story("User Management")
    @allure.title("Test search system users")
    @allure.severity(allure.severity_level.MEDIUM)
    def test_search_system_users(self, authenticated_api_client):
        """Test searching system users"""
        with allure.step("Send GET request with search parameters"):
            response = authenticated_api_client.get(
                "/web/index.php/api/v2/admin/users",
                params={"username": "Admin"}
            )
        
        with allure.step("Verify search response"):
            assert response.status_code == 200
