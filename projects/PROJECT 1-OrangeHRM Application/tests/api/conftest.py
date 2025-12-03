"""
Pytest configuration for API testing
Provides fixtures and setup for API tests
"""
import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.helpers.api_client import OrangeHRMAPIClient
from api.helpers.data_generator import TestDataGenerator


@pytest.fixture(scope="session")
def api_client():
    """
    Create API client instance for the test session
    
    Returns:
        OrangeHRMAPIClient instance
    """
    client = OrangeHRMAPIClient()
    return client


@pytest.fixture(scope="session")
def authenticated_api_client(api_client):
    """
    Create authenticated API client
    
    Returns:
        Authenticated OrangeHRMAPIClient instance
    """
    try:
        api_client.authenticate(username="Admin", password="admin123")
    except Exception as e:
        pytest.skip(f"Authentication failed: {e}")
    
    return api_client


@pytest.fixture(scope="function")
def test_data_generator():
    """
    Provide test data generator
    
    Returns:
        TestDataGenerator instance
    """
    return TestDataGenerator()


@pytest.fixture(scope="function")
def employee_data(test_data_generator):
    """Generate employee test data"""
    return test_data_generator.generate_employee_data()


@pytest.fixture(scope="function")
def leave_request_data(test_data_generator):
    """Generate leave request test data"""
    return test_data_generator.generate_leave_request_data()


@pytest.fixture(scope="function")
def user_data(test_data_generator):
    """Generate user test data"""
    return test_data_generator.generate_user_data()


@pytest.fixture(scope="function")
def candidate_data(test_data_generator):
    """Generate candidate test data"""
    return test_data_generator.generate_candidate_data()
