"""
Regression Suite 1: Authentication & Core Navigation
Tests core authentication flows and main navigation functionality
"""
import pytest
import allure
from playwright.sync_api import Page, expect


@pytest.mark.regression
@pytest.mark.regression_auth
@allure.feature("Authentication & Navigation")
@allure.suite("Regression Suite 1")
class TestAuthenticationAndNavigation:
    """Test suite for authentication and core navigation"""

    @allure.story("User Login")
    @allure.title("Test successful login with valid credentials")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_valid_login(self, page: Page):
        """Test successful login with valid credentials"""
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        
        # Fill credentials
        page.fill('input[name="username"]', "Admin")
        page.fill('input[name="password"]', "admin123")
        page.click('button[type="submit"]')
        
        # Verify successful login
        page.wait_for_url("**/dashboard/**", timeout=30000)
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_invalid_login_wrong_password(self, page: Page):
        """Test login failure with incorrect password"""
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        
        page.fill('input[name="username"]', "Admin")
        page.fill('input[name="password"]', "wrongpassword")
        page.click('button[type="submit"]')
        
        # Verify error message
        expect(page.locator('.oxd-alert-content')).to_be_visible(timeout=5000)
        page.wait_for_timeout(2000)

    def test_main_menu_navigation(self, page: Page):
        """Test navigation through main menu items"""
        # Verify all main menu items are accessible
        menu_items = [
            "Admin", "PIM", "Leave", "Time", "Recruitment",
            "My Info", "Performance", "Dashboard", "Directory", "Buzz"
        ]
        
        for item in menu_items:
            menu_locator = page.locator(f'.oxd-main-menu-item:has-text("{item}")')
            expect(menu_locator).to_be_visible(timeout=10000)
        
        page.wait_for_timeout(2000)

    def test_user_dropdown_menu(self, page: Page):
        """Test user dropdown menu functionality"""
        # Click user dropdown
        page.click('.oxd-userdropdown-tab')
        page.wait_for_timeout(1000)
        
        # Verify dropdown options
        expect(page.locator('a:has-text("Logout")')).to_be_visible(timeout=5000)
        expect(page.locator('a:has-text("About")')).to_be_visible(timeout=5000)
        page.wait_for_timeout(2000)

    def test_logout_functionality(self, page: Page):
        """Test logout functionality"""
        # Click user dropdown and logout
        page.click('.oxd-userdropdown-tab')
        page.wait_for_timeout(1000)
        page.click('a:has-text("Logout")')
        
        # Verify redirected to login page
        page.wait_for_url("**/auth/login", timeout=10000)
        expect(page.locator('input[name="username"]')).to_be_visible(timeout=5000)
        page.wait_for_timeout(2000)

    def test_dashboard_widgets_visibility(self, page: Page):
        """Test dashboard widgets are visible after login"""
        # Navigate to dashboard
        page.click('.oxd-main-menu-item:has-text("Dashboard")')
        page.wait_for_load_state('domcontentloaded')
        
        # Verify dashboard content
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_contain_text("Dashboard", timeout=10000)
        page.wait_for_timeout(2000)
