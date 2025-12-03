from playwright.sync_api import sync_playwright
import time

def debug_execution():
    print("Starting Debug Execution...")
    with sync_playwright() as p:
        # Launch browser in headed mode with stronger SSL ignore
        browser = p.chromium.launch(
            headless=False, 
            slow_mo=1000,
            args=['--ignore-certificate-errors']
        )
        context = browser.new_context(ignore_https_errors=True)
        page = context.new_page()

        try:
            print("Navigating to login page...")
            page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=60000)
            page.wait_for_load_state('domcontentloaded')
            
            print("Waiting for username input...")
            # Try multiple selectors
            try:
                page.wait_for_selector("input[name='username']", state='visible', timeout=30000)
            except:
                print("Standard selector failed. Dumping page content...")
                print(page.title())
                raise

            print("Filling credentials...")
            page.get_by_placeholder("Username").fill("Admin")
            page.get_by_placeholder("Password").fill("admin123")
            
            print("Clicking login...")
            page.click("button[type='submit']")
            
            print("Waiting for dashboard...")
            # Wait for a key element on the dashboard
            page.wait_for_selector('.oxd-topbar-header-userarea', state='visible', timeout=30000)
            print("Login Successful! Dashboard visible.")
            
            # Now try to navigate to a module to prove it works
            print("Navigating to Admin module...")
            page.click("a[href*='viewAdminModule']")
            page.wait_for_load_state('domcontentloaded')
            print("Admin module loaded.")
            
            time.sleep(5) # Keep open for user to see

        except Exception as e:
            print(f"Execution Failed: {e}")
            # Capture screenshot on failure
            page.screenshot(path="debug_failure.png")
            print("Screenshot saved to debug_failure.png")
        finally:
            browser.close()
            print("Browser closed.")

if __name__ == "__main__":
    debug_execution()
