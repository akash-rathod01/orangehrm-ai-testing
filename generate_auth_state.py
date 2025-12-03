"""
Script to generate authentication state for OrangeHRM tests
"""
from playwright.sync_api import sync_playwright
import time

def generate_auth_state():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to login page
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=120000)
        
        # Wait for login form to be visible
        page.wait_for_selector('input[name="username"]', state="visible", timeout=30000)
        page.wait_for_load_state("domcontentloaded")
        
        # Fill in credentials
        page.fill('input[name="username"]', "Admin")
        page.fill('input[name="password"]', "admin123")
        
        # Click login button and wait for navigation
        page.click('button[type="submit"]')
        
        # Wait for successful login - dashboard should load
        # Wait for successful login - dashboard should load
        page.wait_for_url("**/dashboard/**", timeout=30000)
        
        # Save storage state
        output_path = "projects/PROJECT 1-OrangeHRM Application/tests/state.json"
        context.storage_state(path=output_path)
        print(f"Authentication state saved to {output_path}")
        
        browser.close()

if __name__ == "__main__":
    generate_auth_state()
