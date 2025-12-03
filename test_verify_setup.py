"""
Simple test to verify pytest-playwright setup
"""
import pytest
from playwright.sync_api import Page, expect

def test_basic_navigation(page: Page):
    """Test basic navigation without authentication"""
    page.goto("https://example.com", timeout=60000)
    page.wait_for_load_state("domcontentloaded")
    expect(page).to_have_title("Example Domain")
    print("✓ Basic navigation test passed!")

def test_orangehrm_login_page(page: Page):
    """Test OrangeHRM login page loads"""
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_selector("input[name='username']", state="visible", timeout=10000)
    expect(page.locator("input[name='username']")).to_be_visible()
    print("✓ OrangeHRM login page test passed!")
