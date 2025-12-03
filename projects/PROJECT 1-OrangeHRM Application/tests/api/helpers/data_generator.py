"""
Test Data Generator for API Testing
Provides utilities to generate test data for API requests
"""
from datetime import datetime, timedelta
import random
import string


class TestDataGenerator:
    """Generate test data for API testing"""
    
    @staticmethod
    def generate_employee_data(first_name: str = None, last_name: str = None) -> dict:
        """Generate employee data for API testing"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        
        return {
            "firstName": first_name or f"Test{timestamp}",
            "lastName": last_name or f"User{timestamp}",
            "middleName": "API",
            "employeeId": f"EMP{timestamp}",
            "empPicture": None
        }
    
    @staticmethod
    def generate_leave_request_data() -> dict:
        """Generate leave request data"""
        start_date = datetime.now() + timedelta(days=7)
        end_date = start_date + timedelta(days=3)
        
        return {
            "leaveTypeId": 1,
            "fromDate": start_date.strftime("%Y-%m-%d"),
            "toDate": end_date.strftime("%Y-%m-%d"),
            "comment": "API Test Leave Request"
        }
    
    @staticmethod
    def generate_user_data() -> dict:
        """Generate system user data"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        
        return {
            "username": f"testuser{timestamp}",
            "password": "TestPass123!",
            "status": "Enabled",
            "userRoleId": 2,  # ESS role
            "empNumber": None
        }
    
    @staticmethod
    def generate_candidate_data() -> dict:
        """Generate recruitment candidate data"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        
        return {
            "firstName": f"Candidate{timestamp}",
            "lastName": "Test",
            "email": f"candidate{timestamp}@test.com",
            "contactNumber": f"+1234567{random.randint(1000, 9999)}",
            "vacancyId": 1
        }
    
    @staticmethod
    def generate_random_string(length: int = 10) -> str:
        """Generate random string"""
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
    @staticmethod
    def generate_random_email() -> str:
        """Generate random email"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        return f"test{timestamp}@example.com"
