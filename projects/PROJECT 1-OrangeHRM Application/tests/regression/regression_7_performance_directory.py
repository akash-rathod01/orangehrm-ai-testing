"""
Regression Suite 7: Performance, Directory & Social (Buzz)
Tests performance reviews, employee directory, and social features
"""
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.regression
@pytest.mark.regression_performance
class TestPerformanceDirectoryBuzz:
    """Test suite for performance, directory, and social features"""

    def test_navigate_to_performance_module(self, page: Page):
        """Test navigation to Performance module"""
        page.click('.oxd-main-menu-item:has-text("Performance")')
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_navigate_to_directory_module(self, page: Page):
        """Test navigation to Directory module"""
        page.click('.oxd-main-menu-item:has-text("Directory")')
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_directory_search_functionality(self, page: Page):
        """Test directory search"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/directory/viewDirectory', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Fill search field
        page.locator("input[placeholder='Type for hints...']").wait_for(state='visible', timeout=10000)
        page.fill("input[placeholder='Type for hints...']", "Peter")
        page.wait_for_timeout(3000)
        
        # Click search button
        page.locator("button[type='submit']").wait_for(state='visible', timeout=10000)
        page.click("button[type='submit']")
        page.wait_for_timeout(3000)

    def test_navigate_to_buzz_module(self, page: Page):
        """Test navigation to Buzz module"""
        page.click('.oxd-main-menu-item:has-text("Buzz")')
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_buzz_post_creation(self, page: Page):
        """Test creating a buzz post"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/buzz/viewBuzz', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Fill post content
        page.locator("textarea.oxd-buzz-post-input").wait_for(state='visible', timeout=10000)
        page.fill("textarea.oxd-buzz-post-input", "Automated Test Post")
        page.wait_for_timeout(3000)
        
        # Submit post
        page.locator("button[type='submit']").wait_for(state='visible', timeout=10000)
        page.click("button[type='submit']")
        page.wait_for_timeout(3000)

    def test_my_info_access(self, page: Page):
        """Test accessing My Info page"""
        page.click('.oxd-main-menu-item:has-text("My Info")')
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_performance_reviews_access(self, page: Page):
        """Test accessing performance reviews"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/performance/searchEvaluatePerformanceReview', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_dashboard_access(self, page: Page):
        """Test accessing dashboard"""
        page.click('.oxd-main-menu-item:has-text("Dashboard")')
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_contain_text("Dashboard", timeout=10000)
        page.wait_for_timeout(2000)
