"""
Regression Suite 5: Time & Attendance Tracking
Tests time tracking, attendance records, and timesheet functionality
"""
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.regression
@pytest.mark.regression_time
class TestTimeAndAttendance:
    """Test suite for time and attendance tracking"""

    def test_navigate_to_time_module(self, page: Page):
        """Test navigation to Time module"""
        page.click('.oxd-main-menu-item:has-text("Time")')
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_view_timesheets(self, page: Page):
        """Test viewing timesheets"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/time/viewEmployeeTimesheet', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_my_timesheet_access(self, page: Page):
        """Test accessing my timesheet"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/time/viewMyTimesheet', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_attendance_records_access(self, page: Page):
        """Test accessing attendance records"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/time/viewAttendanceRecord', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_project_reports_access(self, page: Page):
        """Test accessing project reports"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/time/displayProjectReportCriteria', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_employee_reports_access(self, page: Page):
        """Test accessing employee time reports"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/time/displayEmployeeReportCriteria', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_project_info_access(self, page: Page):
        """Test accessing project information"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/time/viewProjects', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)
