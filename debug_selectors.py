from playwright.sync_api import sync_playwright
import time

def debug_orangehrm_selectors():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        print("Logging in...")
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        page.wait_for_selector("input[name='username']")
        page.fill("input[name='username']", "Admin")
        page.fill("input[name='password']", "admin123")
        page.click("button[type='submit']")
        page.wait_for_load_state('networkidle')
        
        print("Checking Sidebar Selectors...")
        try:
            page.wait_for_selector(".oxd-main-menu-item", timeout=5000)
            items = page.query_selector_all(".oxd-main-menu-item")
            print(f"Found {len(items)} sidebar items.")
            for item in items:
                print(f"  - Href: {item.get_attribute('href')}")
        except Exception as e:
            print(f"Sidebar error: {e}")

        print("\nChecking Topbar Selectors (PIM)...")
        try:
            page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewPimModule")
            page.wait_for_load_state('networkidle')
            page.wait_for_selector("nav.oxd-topbar-body-nav li a", timeout=5000)
            items = page.query_selector_all("nav.oxd-topbar-body-nav li a")
            print(f"Found {len(items)} topbar items.")
            for item in items:
                print(f"  - Href: {item.get_attribute('href')}")
        except Exception as e:
            print(f"Topbar error: {e}")

        browser.close()

if __name__ == "__main__":
    debug_orangehrm_selectors()
