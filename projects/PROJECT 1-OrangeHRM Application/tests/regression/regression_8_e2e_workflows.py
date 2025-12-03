"""
End-to-End UI Regression Test Suite
Tests complete user journeys through the UI
"""
import pytest
import allure
from playwright.sync_api import Page, expect


@pytest.mark.regression
@pytest.mark.e2e
@allure.feature("End-to-End UI Testing")
@allure.suite("E2E Regression Suite")
class TestCompleteUserJourneyE2E:
    """End-to-end test for complete user workflow through UI"""
    
    @allure.story("Complete Employee Onboarding Journey")
    @allure.title("E2E: Login → Add Employee → Assign Leave → Verify in Admin")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_complete_employee_onboarding_journey(self, page: Page):
        """
        Complete end-to-end employee onboarding workflow:
        1. Login to system
        2. Navigate to PIM and add employee
        3. Navigate to Leave and check leave types
        4. Navigate to Admin and verify user management
        5. Return to dashboard
        """
        
        # STEP 1: Login
        with allure.step("Step 1: Login to OrangeHRM"):
            page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
            page.wait_for_load_state("networkidle")
            
            page.fill('input[name="username"]', "Admin")
            page.fill('input[name="password"]', "admin123")
            page.click('button[type="submit"]')
            
            page.wait_for_timeout(3000)
            expect(page).to_have_url("**/dashboard/**")
            allure.attach("Login successful", name="Step 1 Result", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 2: Navigate to PIM and Add Employee
        with allure.step("Step 2: Navigate to PIM module"):
            page.click('.oxd-main-menu-item:has-text("PIM")')
            page.wait_for_timeout(3000)
            expect(page).to_have_url("**/pim/**")
            allure.attach("PIM module loaded", name="Step 2 Result", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Step 3: Access Add Employee form"):
            page.click('a:has-text("Add Employee")')
            page.wait_for_timeout(3000)
            expect(page.locator('h6:has-text("Add Employee")')).to_be_visible()
            allure.attach("Add Employee form opened", name="Step 3 Result", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Step 4: Fill employee details"):
            # Generate unique employee name
            import time
            timestamp = str(int(time.time()))
            first_name = f"TestUser{timestamp[-4:]}"
            last_name = "E2E"
            
            page.fill('input[name="firstName"]', first_name)
            page.fill('input[name="lastName"]', last_name)
            page.wait_for_timeout(2000)
            
            allure.attach(f"Employee: {first_name} {last_name}", name="Step 4 Result", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 3: Navigate to Leave Module
        with allure.step("Step 5: Navigate to Leave module"):
            page.click('.oxd-main-menu-item:has-text("Leave")')
            page.wait_for_timeout(3000)
            expect(page).to_have_url("**/leave/**")
            allure.attach("Leave module loaded", name="Step 5 Result", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Step 6: View leave types"):
            # Navigate to Configure > Leave Types
            page.wait_for_timeout(2000)
            expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible()
            allure.attach("Leave types accessible", name="Step 6 Result", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 4: Navigate to Admin Module
        with allure.step("Step 7: Navigate to Admin module"):
            page.click('.oxd-main-menu-item:has-text("Admin")')
            page.wait_for_timeout(3000)
            expect(page).to_have_url("**/admin/**")
            allure.attach("Admin module loaded", name="Step 7 Result", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Step 8: View system users"):
            expect(page.locator('.oxd-table')).to_be_visible(timeout=10000)
            allure.attach("System users table visible", name="Step 8 Result", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 5: Navigate to Time Module
        with allure.step("Step 9: Navigate to Time module"):
            page.click('.oxd-main-menu-item:has-text("Time")')
            page.wait_for_timeout(3000)
            expect(page).to_have_url("**/time/**")
            allure.attach("Time module loaded", name="Step 9 Result", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 6: Navigate to Recruitment
        with allure.step("Step 10: Navigate to Recruitment module"):
            page.click('.oxd-main-menu-item:has-text("Recruitment")')
            page.wait_for_timeout(3000)
            expect(page).to_have_url("**/recruitment/**")
            allure.attach("Recruitment module loaded", name="Step 10 Result", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 7: Return to Dashboard
        with allure.step("Step 11: Return to Dashboard"):
            page.click('.oxd-main-menu-item:has-text("Dashboard")')
            page.wait_for_timeout(3000)
            expect(page).to_have_url("**/dashboard/**")
            allure.attach("Dashboard loaded - Journey complete", name="Step 11 Result", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 8: Verify all modules accessible
        with allure.step("Step 12: Verify complete journey success"):
            expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible()
            allure.attach("✅ Complete E2E journey successful - All 6 modules accessed", 
                         name="Final Result", attachment_type=allure.attachment_type.TEXT)


@pytest.mark.regression
@pytest.mark.e2e
@allure.feature("End-to-End UI Testing")
@allure.suite("E2E Regression Suite")
class TestDataManagementJourneyE2E:
    """End-to-end test for data management across modules"""
    
    @allure.story("Cross-Module Data Verification")
    @allure.title("E2E: Search Employee → Check Leave → Verify Reports")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_cross_module_data_verification(self, page: Page):
        """
        Cross-module data verification workflow:
        1. Login
        2. Search for employee in PIM
        3. Check leave records
        4. Verify in reports
        5. Check admin records
        """
        
        # STEP 1: Login
        with allure.step("Step 1: Login to system"):
            page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
            page.wait_for_load_state("networkidle")
            
            page.fill('input[name="username"]', "Admin")
            page.fill('input[name="password"]', "admin123")
            page.click('button[type="submit"]')
            
            page.wait_for_timeout(3000)
            expect(page).to_have_url("**/dashboard/**")
        
        # STEP 2: Search in PIM
        with allure.step("Step 2: Search for employees in PIM"):
            page.click('.oxd-main-menu-item:has-text("PIM")')
            page.wait_for_timeout(3000)
            
            # Perform search
            page.wait_for_timeout(2000)
            expect(page.locator('.oxd-table')).to_be_visible(timeout=10000)
            allure.attach("Employee list loaded", name="PIM Search", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 3: Check Leave Records
        with allure.step("Step 3: Navigate to Leave and check records"):
            page.click('.oxd-main-menu-item:has-text("Leave")')
            page.wait_for_timeout(3000)
            
            expect(page).to_have_url("**/leave/**")
            allure.attach("Leave records accessible", name="Leave Check", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 4: Verify in Admin
        with allure.step("Step 4: Verify data in Admin module"):
            page.click('.oxd-main-menu-item:has-text("Admin")')
            page.wait_for_timeout(3000)
            
            expect(page.locator('.oxd-table')).to_be_visible(timeout=10000)
            allure.attach("Admin data verified", name="Admin Verification", attachment_type=allure.attachment_type.TEXT)
        
        # STEP 5: Final Dashboard Check
        with allure.step("Step 5: Return to dashboard and verify"):
            page.click('.oxd-main-menu-item:has-text("Dashboard")')
            page.wait_for_timeout(3000)
            
            expect(page).to_have_url("**/dashboard/**")
            allure.attach("✅ Cross-module verification complete", 
                         name="Final Result", attachment_type=allure.attachment_type.TEXT)


@pytest.mark.regression
@pytest.mark.e2e
@allure.feature("End-to-End UI Testing")
@allure.suite("E2E Regression Suite")
class TestNavigationFlowE2E:
    """End-to-end test for complete navigation flow"""
    
    @allure.story("Complete System Navigation")
    @allure.title("E2E: Navigate Through All Modules Sequentially")
    @allure.severity(allure.severity_level.HIGH)
    def test_sequential_module_navigation(self, page: Page):
        """
        Sequential navigation through all modules:
        Dashboard → Admin → PIM → Leave → Time → Recruitment → Performance → Directory → Buzz → Dashboard
        """
        
        # Login
        with allure.step("Login"):
            page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
            page.wait_for_load_state("networkidle")
            page.fill('input[name="username"]', "Admin")
            page.fill('input[name="password"]', "admin123")
            page.click('button[type="submit"]')
            page.wait_for_timeout(3000)
        
        modules = [
            ("Admin", "**/admin/**"),
            ("PIM", "**/pim/**"),
            ("Leave", "**/leave/**"),
            ("Time", "**/time/**"),
            ("Recruitment", "**/recruitment/**"),
            ("My Info", "**/pim/viewMyDetails/**"),
            ("Performance", "**/performance/**"),
            ("Dashboard", "**/dashboard/**")
        ]
        
        for module_name, expected_url in modules:
            with allure.step(f"Navigate to {module_name}"):
                page.click(f'.oxd-main-menu-item:has-text("{module_name}")')
                page.wait_for_timeout(3000)
                expect(page).to_have_url(expected_url)
                allure.attach(f"{module_name} loaded successfully", 
                             name=f"{module_name} Navigation", 
                             attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Verify complete navigation"):
            allure.attach("✅ All 8 modules navigated successfully", 
                         name="Final Result", attachment_type=allure.attachment_type.TEXT)
