"""
Regression Suite 2: Admin Module - User & System Management
Tests admin operations including user management and system configuration
"""
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.regression
@pytest.mark.regression_admin
class TestAdminOperations:
    """Test suite for admin module operations"""

    def test_navigate_to_admin_module(self, page: Page):
        """Test navigation to Admin module"""
        page.click('.oxd-main-menu-item:has-text("Admin")')
        page.wait_for_load_state('domcontentloaded')
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_contain_text("Admin", timeout=10000)
        page.wait_for_timeout(3000)

    def test_search_system_user(self, page: Page):
        """Test searching for a system user"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Search for Admin user
        page.locator("div.oxd-input-group:has(label:text('Username')) input").wait_for(state='visible', timeout=10000)
        page.fill("div.oxd-input-group:has(label:text('Username')) input", "Admin")
        page.wait_for_timeout(3000)
        
        page.click("button[type='submit']")
        page.wait_for_timeout(3000)
        
        # Verify search results
        expect(page.locator('.oxd-table-card')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_view_system_users_list(self, page: Page):
        """Test viewing system users list"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Verify table is visible
        expect(page.locator('.oxd-table')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_navigate_to_job_titles(self, page: Page):
        """Test navigation to Job Titles section"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewJobTitleList', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_navigate_to_organization(self, page: Page):
        """Test navigation to Organization section"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewOrganizationGeneralInformation', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_admin_user_management_dropdown(self, page: Page):
        """Test Admin dropdown menu navigation"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Verify page loaded correctly
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_reset_search_filters(self, page: Page):
        """Test reset functionality in search filters"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Fill search field
        page.locator("div.oxd-input-group:has(label:text('Username')) input").wait_for(state='visible', timeout=10000)
        page.fill("div.oxd-input-group:has(label:text('Username')) input", "TestUser")
        page.wait_for_timeout(2000)
        
        # Click reset button
        page.click("button[type='reset']")
        page.wait_for_timeout(2000)
        
        # Verify field is cleared
        username_input = page.locator("div.oxd-input-group:has(label:text('Username')) input")
        expect(username_input).to_have_value("", timeout=5000)
        page.wait_for_timeout(2000)
