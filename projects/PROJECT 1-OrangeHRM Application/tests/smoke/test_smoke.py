"""
Smoke Test Suite
Quick critical tests to verify basic functionality
"""
import pytest
import allure
from playwright.sync_api import Page, expect


@pytest.mark.smoke
@allure.feature("Smoke Testing")
@allure.suite("Smoke Test Suite")
class TestCriticalSmoke:
    """Critical smoke tests for basic functionality"""
    
    @allure.story("Authentication")
    @allure.title("Smoke: Verify login functionality")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_smoke_login(self, page: Page):
        """Verify user can login successfully"""
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
        page.wait_for_load_state("networkidle")
        
        page.fill('input[name="username"]', "Admin")
        page.fill('input[name="password"]', "admin123")
        page.click('button[type="submit"]')
        
        page.wait_for_timeout(3000)
        expect(page).to_have_url("**/dashboard/**")
    
    @allure.story("Navigation")
    @allure.title("Smoke: Verify dashboard loads")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_smoke_dashboard(self, page: Page):
        """Verify dashboard is accessible"""
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
        page.wait_for_load_state("networkidle")
        
        page.fill('input[name="username"]', "Admin")
        page.fill('input[name="password"]', "admin123")
        page.click('button[type="submit"]')
        
        page.wait_for_timeout(3000)
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible()
    
    @allure.story("PIM Module")
    @allure.title("Smoke: Verify PIM module accessible")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_smoke_pim_access(self, page: Page):
        """Verify PIM module is accessible"""
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
        page.wait_for_load_state("networkidle")
        
        page.fill('input[name="username"]', "Admin")
        page.fill('input[name="password"]', "admin123")
        page.click('button[type="submit"]')
        page.wait_for_timeout(3000)
        
        page.click('.oxd-main-menu-item:has-text("PIM")')
        page.wait_for_timeout(3000)
        expect(page).to_have_url("**/pim/**")
    
    @allure.story("Admin Module")
    @allure.title("Smoke: Verify Admin module accessible")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_smoke_admin_access(self, page: Page):
        """Verify Admin module is accessible"""
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
        page.wait_for_load_state("networkidle")
        
        page.fill('input[name="username"]', "Admin")
        page.fill('input[name="password"]', "admin123")
        page.click('button[type="submit"]')
        page.wait_for_timeout(3000)
        
        page.click('.oxd-main-menu-item:has-text("Admin")')
        page.wait_for_timeout(3000)
        expect(page).to_have_url("**/admin/**")
    
    @allure.story("Leave Module")
    @allure.title("Smoke: Verify Leave module accessible")
    @allure.severity(allure.severity_level.HIGH)
    def test_smoke_leave_access(self, page: Page):
        """Verify Leave module is accessible"""
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
        page.wait_for_load_state("networkidle")
        
        page.fill('input[name="username"]', "Admin")
        page.fill('input[name="password"]', "admin123")
        page.click('button[type="submit"]')
        page.wait_for_timeout(3000)
        
        page.click('.oxd-main-menu-item:has-text("Leave")')
        page.wait_for_timeout(3000)
        expect(page).to_have_url("**/leave/**")
