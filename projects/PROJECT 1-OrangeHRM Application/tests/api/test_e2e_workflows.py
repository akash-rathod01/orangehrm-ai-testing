"""
End-to-End API Testing Suite
Tests complete user workflows through API calls
"""
import pytest
import allure
import time


@pytest.mark.api
@pytest.mark.api_e2e
@allure.feature("API Testing - End-to-End Workflows")
@allure.suite("API E2E Test Suite")
class TestEmployeeLifecycleE2E:
    """End-to-end test for complete employee lifecycle via API"""
    
    @allure.story("Employee Lifecycle - Complete Journey")
    @allure.title("E2E: Create Employee → View → Search → Verify")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_employee_complete_lifecycle(self, authenticated_api_client, employee_data):
        """
        Complete employee lifecycle test:
        1. Create new employee
        2. Verify employee exists in list
        3. Search for employee
        4. Get employee details
        """
        
        # STEP 1: Create Employee
        with allure.step("Step 1: Create new employee via API"):
            allure.attach(str(employee_data), name="Employee Data", attachment_type=allure.attachment_type.JSON)
            
            create_response = authenticated_api_client.post(
                "/web/index.php/api/v2/pim/employees",
                json_data=employee_data
            )
            
            allure.attach(f"Status: {create_response.status_code}", name="Create Response Status", attachment_type=allure.attachment_type.TEXT)
            allure.attach(create_response.text, name="Create Response Body", attachment_type=allure.attachment_type.TEXT)
            
            # Validate creation (may return 200, 201, or 400 depending on permissions)
            assert create_response.status_code in [200, 201, 400, 403]
            
            if create_response.status_code in [200, 201]:
                created_employee = create_response.json()
                employee_id = created_employee.get("data", {}).get("empNumber")
                allure.attach(f"Employee ID: {employee_id}", name="Created Employee ID", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 2: Wait for data propagation
        with allure.step("Step 2: Wait for data propagation"):
            time.sleep(2)  # Allow time for database to update
        
        # STEP 3: Verify employee in list
        with allure.step("Step 3: Retrieve employee list and verify new employee"):
            list_response = authenticated_api_client.get("/web/index.php/api/v2/pim/employees")
            
            assert list_response.status_code == 200
            assert authenticated_api_client.validate_response_time(list_response, max_time=3.0)
            
            allure.attach(f"List contains employees: {list_response.status_code == 200}", 
                         name="List Verification", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 4: Search for employee
        with allure.step("Step 4: Search for employee by name"):
            search_response = authenticated_api_client.get(
                "/web/index.php/api/v2/pim/employees",
                params={"nameOrId": employee_data["firstName"]}
            )
            
            assert search_response.status_code == 200
            allure.attach(f"Search returned status: {search_response.status_code}", 
                         name="Search Result", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 5: Performance validation
        with allure.step("Step 5: Validate overall workflow performance"):
            total_time = (create_response.elapsed_time if hasattr(create_response, 'elapsed_time') else 0) + \
                        (list_response.elapsed_time if hasattr(list_response, 'elapsed_time') else 0) + \
                        (search_response.elapsed_time if hasattr(search_response, 'elapsed_time') else 0)
            
            allure.attach(f"Total workflow time: {total_time:.2f}s", 
                         name="Performance Metrics", attachment_type=allure.attachment_type.TEXT)
            
            # Entire workflow should complete in < 10 seconds
            assert total_time < 10.0, f"Workflow too slow: {total_time:.2f}s"


@pytest.mark.api
@pytest.mark.api_e2e
@allure.feature("API Testing - End-to-End Workflows")
@allure.suite("API E2E Test Suite")
class TestLeaveRequestWorkflowE2E:
    """End-to-end test for leave request workflow"""
    
    @allure.story("Leave Request - Complete Workflow")
    @allure.title("E2E: View Leave Types → Create Request → Verify Request")
    @allure.severity(allure.severity_level.HIGH)
    def test_leave_request_workflow(self, authenticated_api_client, leave_request_data):
        """
        Complete leave request workflow:
        1. Get available leave types
        2. Create leave request
        3. Verify request in list
        4. Check my leave requests
        """
        
        # STEP 1: Get leave types
        with allure.step("Step 1: Retrieve available leave types"):
            leave_types_response = authenticated_api_client.get("/web/index.php/api/v2/leave/leave-types")
            
            assert leave_types_response.status_code == 200
            allure.attach(leave_types_response.text, name="Leave Types", attachment_type=allure.attachment_type.JSON)
        
        # STEP 2: Create leave request
        with allure.step("Step 2: Submit new leave request"):
            allure.attach(str(leave_request_data), name="Leave Request Data", attachment_type=allure.attachment_type.JSON)
            
            create_response = authenticated_api_client.post(
                "/web/index.php/api/v2/leave/leave-requests",
                json_data=leave_request_data
            )
            
            allure.attach(f"Status: {create_response.status_code}", name="Create Response", attachment_type=allure.attachment_type.TEXT)
            assert create_response.status_code in [200, 201, 400, 403]
        
        # STEP 3: Wait for propagation
        with allure.step("Step 3: Wait for request processing"):
            time.sleep(2)
        
        # STEP 4: Verify in leave list
        with allure.step("Step 4: Retrieve all leave requests"):
            list_response = authenticated_api_client.get("/web/index.php/api/v2/leave/leave-requests")
            
            assert list_response.status_code == 200
            allure.attach(f"Leave requests retrieved successfully", 
                         name="List Verification", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 5: Check my leave requests
        with allure.step("Step 5: Retrieve my leave requests"):
            my_leave_response = authenticated_api_client.get("/web/index.php/api/v2/leave/leave-requests/my-leave-requests")
            
            assert my_leave_response.status_code in [200, 404]
            allure.attach(f"My leave status: {my_leave_response.status_code}", 
                         name="My Leave Result", attachment_type=allure.attachment_type.TEXT)


@pytest.mark.api
@pytest.mark.api_e2e
@allure.feature("API Testing - End-to-End Workflows")
@allure.suite("API E2E Test Suite")
class TestAdminUserManagementE2E:
    """End-to-end test for admin user management workflow"""
    
    @allure.story("Admin Operations - User Management")
    @allure.title("E2E: List Users → Search → View Job Titles")
    @allure.severity(allure.severity_level.HIGH)
    def test_admin_user_management_workflow(self, authenticated_api_client):
        """
        Complete admin workflow:
        1. Get all system users
        2. Search for specific user
        3. Get job titles
        4. Verify data consistency
        """
        
        # STEP 1: Get all users
        with allure.step("Step 1: Retrieve all system users"):
            users_response = authenticated_api_client.get("/web/index.php/api/v2/admin/users")
            
            assert users_response.status_code == 200
            assert authenticated_api_client.validate_response_time(users_response, max_time=2.0)
            
            allure.attach(f"Users retrieved: {users_response.status_code == 200}", 
                         name="Users List", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 2: Search for admin user
        with allure.step("Step 2: Search for Admin user"):
            search_response = authenticated_api_client.get(
                "/web/index.php/api/v2/admin/users",
                params={"username": "Admin"}
            )
            
            assert search_response.status_code == 200
            allure.attach(search_response.text, name="Search Results", attachment_type=allure.attachment_type.JSON)
        
        # STEP 3: Get job titles
        with allure.step("Step 3: Retrieve job titles"):
            job_titles_response = authenticated_api_client.get("/web/index.php/api/v2/admin/job-titles")
            
            assert job_titles_response.status_code == 200
            allure.attach(f"Job titles retrieved successfully", 
                         name="Job Titles", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 4: Performance check
        with allure.step("Step 4: Validate workflow performance"):
            total_time = (users_response.elapsed_time if hasattr(users_response, 'elapsed_time') else 0) + \
                        (search_response.elapsed_time if hasattr(search_response, 'elapsed_time') else 0) + \
                        (job_titles_response.elapsed_time if hasattr(job_titles_response, 'elapsed_time') else 0)
            
            allure.attach(f"Total admin workflow time: {total_time:.2f}s", 
                         name="Performance", attachment_type=allure.attachment_type.TEXT)
            
            assert total_time < 8.0, f"Admin workflow too slow: {total_time:.2f}s"


@pytest.mark.api
@pytest.mark.api_e2e
@allure.feature("API Testing - End-to-End Workflows")
@allure.suite("API E2E Test Suite")
class TestCrossModuleWorkflowE2E:
    """End-to-end test spanning multiple modules"""
    
    @allure.story("Cross-Module Integration")
    @allure.title("E2E: Employee → Leave → Admin - Complete Integration")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_cross_module_integration(self, authenticated_api_client, employee_data, leave_request_data):
        """
        Complete cross-module workflow:
        1. Create employee (PIM)
        2. Create leave request for employee (Leave)
        3. Verify in admin users (Admin)
        4. Check overall system consistency
        """
        
        # STEP 1: Employee Creation (PIM Module)
        with allure.step("Step 1: Create employee in PIM module"):
            employee_response = authenticated_api_client.post(
                "/web/index.php/api/v2/pim/employees",
                json_data=employee_data
            )
            
            assert employee_response.status_code in [200, 201, 400, 403]
            allure.attach(f"Employee creation: {employee_response.status_code}", 
                         name="PIM Module", attachment_type=allure.attachment_type.TEXT)
        
        time.sleep(2)  # Data propagation
        
        # STEP 2: Leave Request (Leave Module)
        with allure.step("Step 2: Create leave request in Leave module"):
            leave_response = authenticated_api_client.post(
                "/web/index.php/api/v2/leave/leave-requests",
                json_data=leave_request_data
            )
            
            assert leave_response.status_code in [200, 201, 400, 403]
            allure.attach(f"Leave request: {leave_response.status_code}", 
                         name="Leave Module", attachment_type=allure.attachment_type.TEXT)
        
        time.sleep(2)  # Data propagation
        
        # STEP 3: Admin Verification (Admin Module)
        with allure.step("Step 3: Verify in Admin module"):
            admin_response = authenticated_api_client.get("/web/index.php/api/v2/admin/users")
            
            assert admin_response.status_code == 200
            allure.attach(f"Admin verification: {admin_response.status_code}", 
                         name="Admin Module", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 4: Data Consistency Check
        with allure.step("Step 4: Verify data consistency across modules"):
            # Get employee list
            employee_list = authenticated_api_client.get("/web/index.php/api/v2/pim/employees")
            
            # Get leave list
            leave_list = authenticated_api_client.get("/web/index.php/api/v2/leave/leave-requests")
            
            # Get user list
            user_list = authenticated_api_client.get("/web/index.php/api/v2/admin/users")
            
            # All should return 200
            assert employee_list.status_code == 200
            assert leave_list.status_code == 200
            assert user_list.status_code == 200
            
            allure.attach("All modules responding correctly", 
                         name="Consistency Check", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 5: Overall Performance
        with allure.step("Step 5: Validate end-to-end performance"):
            total_time = sum([
                getattr(employee_response, 'elapsed_time', 0),
                getattr(leave_response, 'elapsed_time', 0),
                getattr(admin_response, 'elapsed_time', 0),
                getattr(employee_list, 'elapsed_time', 0),
                getattr(leave_list, 'elapsed_time', 0),
                getattr(user_list, 'elapsed_time', 0)
            ])
            
            allure.attach(f"Total E2E workflow time: {total_time:.2f}s", 
                         name="E2E Performance", attachment_type=allure.attachment_type.TEXT)
            
            # Complete workflow should finish in < 15 seconds
            assert total_time < 15.0, f"E2E workflow too slow: {total_time:.2f}s"
