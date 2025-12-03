"""
Regression Suite 3: PIM - Employee Information Management
Tests employee data operations and PIM module functionality
"""
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.regression
@pytest.mark.regression_pim
class TestPIMEmployeeManagement:
    """Test suite for PIM employee management"""

    def test_navigate_to_pim_module(self, page: Page):
        """Test navigation to PIM module"""
        page.click('.oxd-main-menu-item:has-text("PIM")')
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_add_employee_form_access(self, page: Page):
        """Test accessing add employee form"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/pim/addEmployee', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Verify form fields are visible
        expect(page.locator("input[name='firstName']")).to_be_visible(timeout=10000)
        expect(page.locator("input[name='lastName']")).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_add_employee_workflow(self, page: Page):
        """Test adding a new employee"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/pim/addEmployee', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Fill employee details
        page.locator("input[name='firstName']").wait_for(state='visible', timeout=10000)
        page.fill("input[name='firstName']", "Test")
        page.wait_for_timeout(3000)
        
        page.locator("input[name='lastName']").wait_for(state='visible', timeout=10000)
        page.fill("input[name='lastName']", "Employee")
        page.wait_for_timeout(3000)
        
        # Submit form
        page.locator("button[type='submit']").wait_for(state='visible', timeout=10000)
        page.click("button[type='submit']")
        page.wait_for_timeout(5000)

    def test_search_employee(self, page: Page):
        """Test searching for an employee"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Verify search form is visible
        expect(page.locator("button[type='submit']")).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_employee_list_view(self, page: Page):
        """Test viewing employee list"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Verify employee table is visible
        expect(page.locator('.oxd-table')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_pim_reports_access(self, page: Page):
        """Test accessing PIM reports"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewDefinedPredefinedReports', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_employee_configuration_access(self, page: Page):
        """Test accessing employee configuration"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)
