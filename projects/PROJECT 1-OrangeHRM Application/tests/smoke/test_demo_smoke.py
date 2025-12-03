"""
Demo Smoke Test - Slower execution for visibility
Run this to watch the automation in action
"""
import pytest
import allure
from playwright.sync_api import Page, expect


@pytest.mark.smoke
@allure.feature("Demo Smoke Testing")
class TestDemoSmoke:
    """Demo smoke test with extra waits for visibility"""
    
    def test_demo_login_slow(self, page: Page):
        """Demo: Watch the login process"""
        print("\n🚀 Starting demo smoke test...")
        
        # Step 1: Navigate to login page
        print("📍 Step 1: Navigating to OrangeHRM...")
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(5000)  # Wait 5 seconds so you can see
        
        # Step 2: Fill username
        print("👤 Step 2: Entering username...")
        page.fill('input[name="username"]', "Admin")
        page.wait_for_timeout(3000)  # Wait 3 seconds
        
        # Step 3: Fill password
        print("🔑 Step 3: Entering password...")
        page.fill('input[name="password"]', "admin123")
        page.wait_for_timeout(3000)  # Wait 3 seconds
        
        # Step 4: Click login
        print("🖱️  Step 4: Clicking login button...")
        page.click('button[type="submit"]')
        page.wait_for_timeout(5000)  # Wait 5 seconds
        
        # Step 5: Verify dashboard
        print("✅ Step 5: Verifying dashboard loaded...")
        expect(page).to_have_url("**/dashboard/**")
        page.wait_for_timeout(5000)  # Wait 5 seconds so you can see dashboard
        
        print("🎉 Demo smoke test completed successfully!")
