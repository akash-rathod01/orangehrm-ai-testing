"""
API Test Suite: Authentication
Tests authentication and session management APIs
"""
import pytest
import allure
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.helpers.api_client import OrangeHRMAPIClient


@pytest.mark.api
@pytest.mark.api_auth
@allure.feature("API Testing - Authentication")
@allure.suite("API Test Suite 1")
class TestAuthenticationAPI:
    """Test suite for authentication API endpoints"""
    
    @allure.story("User Authentication")
    @allure.title("Test successful authentication with valid credentials")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_valid_authentication(self, api_client):
        """Test authentication with valid credentials"""
        with allure.step("Authenticate with valid credentials"):
            result = api_client.authenticate(username="Admin", password="admin123")
        
        with allure.step("Verify authentication successful"):
            assert result["status"] == "success"
            assert "cookies" in result
            allure.attach(str(result), name="Authentication Response", attachment_type=allure.attachment_type.JSON)
    
    @allure.story("User Authentication")
    @allure.title("Test authentication failure with invalid credentials")
    @allure.severity(allure.severity_level.HIGH)
    def test_invalid_authentication(self):
        """Test authentication with invalid credentials"""
        client = OrangeHRMAPIClient()
        
        with allure.step("Attempt authentication with invalid credentials"):
            with pytest.raises(Exception) as exc_info:
                client.authenticate(username="InvalidUser", password="WrongPassword")
        
        with allure.step("Verify authentication failed"):
            assert "Authentication failed" in str(exc_info.value)
    
    @allure.story("Session Management")
    @allure.title("Test session persistence after authentication")
    @allure.severity(allure.severity_level.HIGH)
    def test_session_persistence(self, authenticated_api_client):
        """Test that session persists after authentication"""
        with allure.step("Verify session cookies exist"):
            assert authenticated_api_client.cookies is not None
            assert len(authenticated_api_client.cookies) > 0
        
        with allure.step("Make authenticated request"):
            response = authenticated_api_client.get("/web/index.php/dashboard/index")
            assert response.status_code == 200
    
    @allure.story("User Authentication")
    @allure.title("Test authentication with empty credentials")
    @allure.severity(allure.severity_level.MEDIUM)
    def test_empty_credentials(self):
        """Test authentication with empty credentials"""
        client = OrangeHRMAPIClient()
        
        with allure.step("Attempt authentication with empty credentials"):
            with pytest.raises(Exception):
                client.authenticate(username="", password="")
