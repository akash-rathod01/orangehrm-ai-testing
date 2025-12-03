"""
Regression Suite 4: Leave Management System
Tests leave request, approval workflows, and leave management functionality
"""
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.regression
@pytest.mark.regression_leave
class TestLeaveManagement:
    """Test suite for leave management operations"""

    def test_navigate_to_leave_module(self, page: Page):
        """Test navigation to Leave module"""
        page.click('.oxd-main-menu-item:has-text("Leave")')
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_view_leave_list(self, page: Page):
        """Test viewing leave list"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/leave/viewLeaveList', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Verify leave list page loaded
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_leave_search_functionality(self, page: Page):
        """Test leave search with filters"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/leave/viewLeaveList', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Click search button
        page.locator("button[type='submit']").wait_for(state='visible', timeout=10000)
        page.click("button[type='submit']")
        page.wait_for_timeout(3000)

    def test_apply_leave_form_access(self, page: Page):
        """Test accessing apply leave form"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/leave/applyLeave', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_my_leave_access(self, page: Page):
        """Test accessing my leave page"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/leave/viewMyLeaveList', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_leave_entitlements_access(self, page: Page):
        """Test accessing leave entitlements"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/leave/viewLeaveEntitlements', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_leave_reports_access(self, page: Page):
        """Test accessing leave reports"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/leave/viewLeaveReports', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_configure_leave_types(self, page: Page):
        """Test accessing leave type configuration"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/leave/viewLeaveTypeList', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)
