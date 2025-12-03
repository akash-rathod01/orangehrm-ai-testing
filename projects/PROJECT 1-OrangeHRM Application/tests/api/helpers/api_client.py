"""
API Client Helper for OrangeHRM
Provides HTTP request wrapper with authentication and common utilities
"""
import requests
import json
from typing import Dict, Any, Optional
import time


class OrangeHRMAPIClient:
    """HTTP client for OrangeHRM API testing"""
    
    def __init__(self, base_url: str = "https://opensource-demo.orangehrmlive.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.token = None
        self.cookies = None
        
    def authenticate(self, username: str = "Admin", password: str = "admin123") -> Dict[str, Any]:
        """
        Authenticate and get session token
        
        Args:
            username: Username for authentication
            password: Password for authentication
            
        Returns:
            Authentication response data
        """
        # OrangeHRM uses cookie-based authentication
        login_url = f"{self.base_url}/web/index.php/auth/validate"
        
        payload = {
            "_token": self._get_csrf_token(),
            "username": username,
            "password": password
        }
        
        response = self.session.post(login_url, data=payload, allow_redirects=False)
        
        if response.status_code in [200, 302]:
            self.cookies = self.session.cookies
            return {"status": "success", "cookies": dict(self.cookies)}
        else:
            raise Exception(f"Authentication failed: {response.status_code}")
    
    def _get_csrf_token(self) -> str:
        """Get CSRF token from login page"""
        response = self.session.get(f"{self.base_url}/web/index.php/auth/login")
        # Extract CSRF token from response (simplified)
        return ""
    
    def get(self, endpoint: str, params: Optional[Dict] = None, **kwargs) -> requests.Response:
        """
        Send GET request
        
        Args:
            endpoint: API endpoint (e.g., '/api/v2/pim/employees')
            params: Query parameters
            **kwargs: Additional request arguments
            
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        start_time = time.time()
        response = self.session.get(url, params=params, **kwargs)
        response.elapsed_time = time.time() - start_time
        return response
    
    def post(self, endpoint: str, data: Optional[Dict] = None, json_data: Optional[Dict] = None, **kwargs) -> requests.Response:
        """
        Send POST request
        
        Args:
            endpoint: API endpoint
            data: Form data
            json_data: JSON data
            **kwargs: Additional request arguments
            
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        start_time = time.time()
        
        if json_data:
            response = self.session.post(url, json=json_data, **kwargs)
        else:
            response = self.session.post(url, data=data, **kwargs)
            
        response.elapsed_time = time.time() - start_time
        return response
    
    def put(self, endpoint: str, data: Optional[Dict] = None, json_data: Optional[Dict] = None, **kwargs) -> requests.Response:
        """Send PUT request"""
        url = f"{self.base_url}{endpoint}"
        start_time = time.time()
        
        if json_data:
            response = self.session.put(url, json=json_data, **kwargs)
        else:
            response = self.session.put(url, data=data, **kwargs)
            
        response.elapsed_time = time.time() - start_time
        return response
    
    def patch(self, endpoint: str, data: Optional[Dict] = None, json_data: Optional[Dict] = None, **kwargs) -> requests.Response:
        """Send PATCH request"""
        url = f"{self.base_url}{endpoint}"
        start_time = time.time()
        
        if json_data:
            response = self.session.patch(url, json=json_data, **kwargs)
        else:
            response = self.session.patch(url, data=data, **kwargs)
            
        response.elapsed_time = time.time() - start_time
        return response
    
    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        """Send DELETE request"""
        url = f"{self.base_url}{endpoint}"
        start_time = time.time()
        response = self.session.delete(url, **kwargs)
        response.elapsed_time = time.time() - start_time
        return response
    
    def validate_response_time(self, response: requests.Response, max_time: float = 0.5) -> bool:
        """
        Validate response time is within acceptable threshold
        
        Args:
            response: Response object
            max_time: Maximum acceptable time in seconds
            
        Returns:
            True if within threshold, False otherwise
        """
        return hasattr(response, 'elapsed_time') and response.elapsed_time < max_time
    
    def validate_status_code(self, response: requests.Response, expected_code: int) -> bool:
        """Validate response status code"""
        return response.status_code == expected_code
    
    def validate_json_schema(self, response: requests.Response, schema: Dict) -> bool:
        """
        Validate response JSON against schema
        
        Args:
            response: Response object
            schema: JSON schema to validate against
            
        Returns:
            True if valid, raises exception if invalid
        """
        from jsonschema import validate, ValidationError
        
        try:
            validate(instance=response.json(), schema=schema)
            return True
        except ValidationError as e:
            raise AssertionError(f"JSON schema validation failed: {e}")
    
    def get_json(self, response: requests.Response) -> Dict:
        """Safely get JSON from response"""
        try:
            return response.json()
        except json.JSONDecodeError:
            raise AssertionError(f"Response is not valid JSON: {response.text}")
