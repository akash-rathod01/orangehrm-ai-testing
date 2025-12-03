"""
Basic test to verify Playwright is working
"""
from playwright.sync_api import sync_playwright
import pytest

def test_basic_playwright():
    """Test that Playwright can launch a browser and navigate"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com", timeout=60000)
        page.wait_for_load_state("domcontentloaded")
        assert "Example Domain" in page.title()
        browser.close()
        print("✓ Basic Playwright test passed!")

if __name__ == "__main__":
    test_basic_playwright()
