import os
import requests
import re
from bs4 import BeautifulSoup
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

class AIAutomationEngine:
    def __init__(self, url, username=None, password=None, depth=2, scan_type='basic', headed=False):
        self.url = url
        self.username = username
        self.password = password
        self.depth = depth
        self.scan_type = scan_type
        self.headed = headed
        self.pages = []
        # Fixed project name as requested by user
        self.project_dir = "projects/PROJECT 1-OrangeHRM Application"
        print(f"Initialized project: {self.project_dir}")
        self.storage_state = os.path.join(self.project_dir, "tests", "state.json")

    def get_site_title(self):
        try:
            response = requests.get(self.url, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            title = soup.title.string if soup.title else "Untitled"
            # Sanitize title for filesystem
            return re.sub(r'[<>:"/\\|?*]', '', title).strip()
        except Exception as e:
            print(f"Error fetching title: {e}")
            return "Untitled"

    def get_next_project_id(self):
        if not os.path.exists('projects'):
            return 1
        existing_projects = [d for d in os.listdir('projects') if os.path.isdir(os.path.join('projects', d)) and d.startswith('PROJECT ')]
        if not existing_projects:
            return 1
        
        ids = []
        for p in existing_projects:
            try:
                # Extract ID from "PROJECT {ID}- {Title}"
                parts = p.split('-')
                if parts:
                    id_part = parts[0].replace('PROJECT', '').strip()
                    ids.append(int(id_part))
            except ValueError:
                continue
        
        return max(ids) + 1 if ids else 1

    def login(self, page):
        if self.username and self.password:
            print(f"Logging in to {self.url}...")
            page.goto(self.url, timeout=60000)
            # Wait for login form to be visible
            page.wait_for_selector("input[name='username']", state="visible", timeout=30000)
            page.wait_for_load_state('domcontentloaded')
            # OrangeHRM specific selectors (can be generalized later with AI)
            page.fill("input[name='username']", self.username)
            page.fill("input[name='password']", self.password)
            page.click("button[type='submit']")
            # Wait for navigation after login
            page.wait_for_load_state('networkidle', timeout=30000)
            # Additional wait for dashboard to be visible
            page.wait_for_selector('.oxd-topbar-header-breadcrumb', state="visible", timeout=10000)
            # Save state
            page.context.storage_state(path=self.storage_state)
            print("Login successful. Session saved.")
        else:
            print("No credentials provided. Skipping login.")

    def scan_and_crawl(self):
        print(f"Scanning and crawling {self.url} with depth {self.depth}...")
        
        # Import Axe only if needed to avoid errors if not installed
        if self.scan_type == 'full':
            try:
                from axe_playwright_python.sync_playwright import Axe
            except ImportError:
                print("Warning: axe-playwright-python not found. Skipping accessibility scan.")
                self.scan_type = 'basic'

        if not sync_playwright:
            print("WARNING: Playwright not installed. Skipping crawl.")
            self.pages = [self.url]
            return

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=not self.headed)
            context = browser.new_context(ignore_https_errors=True)
            page = context.new_page()
            
            # Network Sniffer
            api_endpoints = set()
            if self.scan_type == 'full':
                page.on("request", lambda request: api_endpoints.add(request.url) if request.resource_type in ["xhr", "fetch"] else None)

            visited = set()
            queue = [(self.url, 0)] # (url, current_depth)
            self.pages = []
            accessibility_violations = []

            try:
                # Initial Login
                if self.username and self.password:
                    self.login(page)
                
                # --- OrangeHRM Specific: Harvest Menu Links First ---
                print("Harvesting Main Menu and Sub-Menu links...")
                menu_links = set()
                
                # 1. Main Sidebar Links
                try:
                    page.wait_for_selector(".oxd-main-menu-item", timeout=10000)
                    sidebar_elements = page.query_selector_all(".oxd-main-menu-item")
                    for el in sidebar_elements:
                        href = el.get_attribute("href")
                        if href:
                            full_url = self._make_absolute(href)
                            menu_links.add(full_url)
                            print(f"Found Module: {full_url}")
                except Exception as e:
                    print(f"Could not harvest sidebar: {e}")

                # Add menu links to queue with priority (depth 1)
                for link in menu_links:
                    if link not in visited:
                        queue.append((link, 1))

                while queue:
                    current_url, current_depth = queue.pop(0)
                    if current_url in visited or current_depth > self.depth:
                        continue
                    
                    if current_url not in self.pages:
                         self.pages.append(current_url)

                    print(f"Crawling: {current_url} (Depth: {current_depth})")
                    try:
                        page.goto(current_url, timeout=60000)
                        page.wait_for_load_state('domcontentloaded', timeout=30000)
                        visited.add(current_url)
                        
                        # --- OrangeHRM Specific: Harvest Top Bar (Sub-Modules) ---
                        if current_depth < self.depth:
                            try:
                                # Wait briefly for nav to settle
                                page.wait_for_timeout(1000) 
                                topbar_links = page.query_selector_all("nav.oxd-topbar-body-nav li a")
                                for el in topbar_links:
                                    href = el.get_attribute("href")
                                    if href:
                                        full_url = self._make_absolute(href)
                                        if full_url not in visited:
                                            # Prioritize sub-modules
                                            queue.insert(0, (full_url, current_depth + 1)) 
                                            print(f"  Found Sub-Module: {full_url}")
                            except Exception:
                                pass # Not all pages have top bars

                        # Accessibility Scan
                        if self.scan_type == 'full':
                            try:
                                results = Axe().analyze(page)
                                if results.violations:
                                    accessibility_violations.append({
                                        "url": current_url,
                                        "violations": len(results.violations)
                                    })
                            except Exception as axe_err:
                                print(f"Axe Error on {current_url}: {axe_err}")

                        # Standard link extraction for deeper crawling
                        if current_depth < self.depth:
                            links = page.eval_on_selector_all("a", "elements => elements.map(e => e.href)")
                            for link in links:
                                if base_domain in link and link not in visited:
                                    queue.append((link, current_depth + 1))
                                    
                    except Exception as nav_err:
                        print(f"Failed to visit {current_url}: {nav_err}")

                # ... (Report saving logic remains same) ...
                print(f"Found {len(self.pages)} pages.")
                
                # Identify modules with better logic
                self.modules = {}
                for link in self.pages:
                    # OrangeHRM URL pattern: .../index.php/{MODULE}/{ACTION}
                    if 'index.php' in link:
                        parts = link.split('index.php/')
                        if len(parts) > 1:
                            path_parts = parts[1].split('/')
                            if path_parts:
                                module_name = path_parts[0] # e.g., 'pim', 'admin'
                                if module_name not in self.modules:
                                    self.modules[module_name] = []
                                self.modules[module_name].append(link)
                
                print(f"Identified modules: {list(self.modules.keys())}")
                
            except Exception as e:
                print(f"Error crawling: {e}")
            finally:
                browser.close()

        # --- Fallback: If no modules found (e.g. crawling failed), inject known OrangeHRM modules ---
        if not getattr(self, 'modules', None):
            print("WARNING: No modules discovered dynamically. Using fallback OrangeHRM module list.")
            base_url = self.url.split('/web/')[0] + "/web/index.php"
            fallback_modules = {
                "admin": [f"{base_url}/admin/viewAdminModule", f"{base_url}/admin/viewSystemUsers"],
                "pim": [f"{base_url}/pim/viewPimModule", f"{base_url}/pim/addEmployee"],
                "leave": [f"{base_url}/leave/viewLeaveModule", f"{base_url}/leave/viewLeaveList"],
                "time": [f"{base_url}/time/viewTimeModule"],
                "recruitment": [f"{base_url}/recruitment/viewRecruitmentModule"],
                "my_info": [f"{base_url}/pim/viewMyDetails"],
                "performance": [f"{base_url}/performance/viewPerformanceModule"],
                "dashboard": [f"{base_url}/dashboard/index"],
                "directory": [f"{base_url}/directory/viewDirectory"],
                "maintenance": [f"{base_url}/maintenance/viewMaintenanceModule"],
                "buzz": [f"{base_url}/buzz/viewBuzz"]
            }
            self.modules = fallback_modules
            # Also add these to self.pages so they are tracked
            for links in self.modules.values():
                self.pages.extend(links)
            print(f"Injected fallback modules: {list(self.modules.keys())}")

    def _make_absolute(self, href):
        if href.startswith('http'):
            return href
        base = self.url.split('/web/')[0]
        return f"{base}{href}" if href.startswith('/') else f"{base}/{href}"

    def generate_framework(self):
        print(f"Generating Playwright framework structure in {self.project_dir}...")
        os.makedirs(os.path.join(self.project_dir, 'pages'), exist_ok=True)
        os.makedirs(os.path.join(self.project_dir, 'tests'), exist_ok=True)
        os.makedirs(os.path.join(self.project_dir, 'dashboard'), exist_ok=True)

    def create_page_objects(self):
        # Placeholder for future AI Page Object generation
        pass

    def create_test_scripts(self):
        print("Creating AI-driven test scripts...")
        
        # Create conftest.py (Keep existing logic)
        conftest_content = """
import pytest
import os
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    if not sync_playwright:
        pytest.skip("Playwright not installed")
    state_path = os.path.join(os.path.dirname(__file__), "state.json")
    args = {
        **browser_context_args,
        "ignore_https_errors": True
    }
    if os.path.exists(state_path):
        args["storage_state"] = state_path
    return args

@pytest.fixture(scope="function", autouse=True)
def login_if_needed(page):
    # Check if logged in by looking for dashboard or specific element
    try:
        page.wait_for_selector('.oxd-topbar-header-breadcrumb', state='visible', timeout=3000)
    except:
        # Not logged in, perform login
        print("Not logged in. Performing login...")
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        page.fill("input[name='username']", "Admin")
        page.fill("input[name='password']", "admin123")
        page.click("button[type='submit']")
        page.wait_for_selector('.oxd-topbar-header-breadcrumb', state='visible', timeout=30000)

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    headed = os.getenv("HEADED", "false").lower() == "true"
    return {
        **browser_type_launch_args,
        "headless": not headed,
        "slow_mo": 500 if headed else 0
    }
"""
        with open(os.path.join(self.project_dir, "tests/conftest.py"), 'w') as f:
            f.write(conftest_content)

        # Check for workflows.json
        workflow_path = "workflows.json"
        if os.path.exists(workflow_path):
            import json
            print("Found workflows.json. Generating workflow tests...")
            with open(workflow_path, 'r') as f:
                data = json.load(f)
                
            workflow_test_path = os.path.join(self.project_dir, "tests/test_workflows.py")
            with open(workflow_test_path, 'w') as f:
                f.write("import pytest\n")
                f.write("pytest.importorskip('playwright')\n")
                f.write("from playwright.sync_api import Page, expect\n\n")
                
                for wf in data.get("workflows", []):
                    test_name = "test_" + re.sub(r'[^a-zA-Z0-9]', '_', wf['name'].lower())
                    f.write(f"def {test_name}(page: Page):\n")
                    f.write(f"    # Workflow: {wf['name']}\n")
                    
                    for step in wf['steps']:
                        action = step.get('action')
                        if action == 'navigate':
                            f.write(f"    page.goto('{step['url']}', timeout=60000)\n")
                            f.write(f"    page.wait_for_load_state('domcontentloaded')\n")
                            f.write(f"    page.wait_for_timeout(3000) # User requested wait\n")
                        elif action == 'click':
                            f.write(f"    # Wait for element and click\n")
                            f.write(f"    page.locator(\"{step['selector']}\").wait_for(state='visible', timeout=10000)\n")
                            f.write(f"    page.click(\"{step['selector']}\")\n")
                            f.write(f"    page.wait_for_timeout(3000) # User requested wait\n")
                        elif action == 'fill':
                            f.write(f"    # Wait for input and fill\n")
                            f.write(f"    page.locator(\"{step['selector']}\").wait_for(state='visible', timeout=10000)\n")
                            f.write(f"    page.fill(\"{step['selector']}\", \"{step['value']}\")\n")
                            f.write(f"    page.wait_for_timeout(3000) # User requested wait\n")
                        elif action == 'wait':
                            f.write(f"    page.wait_for_timeout({step.get('ms', 1000)})\n")
                            
                    f.write("\n")

        # Create tests for each module
        if hasattr(self, 'modules') and self.modules:
            for module, links in self.modules.items():
                script_path = os.path.join(self.project_dir, f"tests/test_{module}.py")
                with open(script_path, 'w') as f:
                    f.write(f"import pytest\n")
                    f.write(f"from playwright.sync_api import Page, expect\n\n")
                    f.write(f"# Auto-generated tests for {module.upper()} module\n\n")
                    
                    for i, link in enumerate(links):
                        # Try to derive a meaningful test name from the URL
                        # e.g., .../admin/viewSystemUsers -> test_view_system_users
                        try:
                            parts = link.split('/')
                            action = parts[-1]
                            if not action or action == module: 
                                action = parts[-2] if len(parts) > 1 else f"page_{i}"
                            
                            # Clean up action name
                            test_suffix = re.sub(r'[^a-zA-Z0-9]', '_', action)
                            test_name = f"test_{module}_{test_suffix}"
                        except:
                            test_name = f"test_{module}_page_{i}"

                        f.write(f"def {test_name}(page: Page):\n")
                        f.write(f"    \"\"\"Test navigation to {link}\"\"\"\n")
                        f.write(f"    page.goto('{link}', timeout=60000)\n")
                        f.write(f"    page.wait_for_load_state('domcontentloaded')\n")
                        f.write(f"    expect(page).to_have_url('{link}')\n")
                        f.write(f"    # Verify page content loaded\n")
                        f.write(f"    expect(page.locator('.oxd-topbar-header-title')).to_be_visible(timeout=10000)\n")
                        f.write(f"    page.wait_for_timeout(3000) # User requested wait\n\n")
        else:
            print("No modules detected to generate tests for.")

    def execute_tests(self):
        print(f"Executing tests using pytest in {self.project_dir}...")
        import sys
        import subprocess
        
        # Use absolute paths
        project_abs_path = os.path.abspath(self.project_dir)
        
        # Construct command
        # We will run pytest FROM the project directory to avoid path issues
        cmd = [
            sys.executable, "-m", "pytest",
            "tests",  # Relative to project_abs_path
            "-v",
            "--maxfail=1",
            "--disable-warnings"
        ]
        
        if self.headed:
            cmd.append("--headed")
            
        print(f"Running command: {cmd} in {project_abs_path}")
        
        try:
            # Run subprocess with cwd set to the project directory
            # We don't capture output because we want it to stream to the console for the user to see
            # But we will check return code
            subprocess.run(cmd, cwd=project_abs_path, check=True)
        except subprocess.CalledProcessError as e:
            print(f"Test execution failed with exit code {e.returncode}")
        except Exception as e:
            print(f"Error executing tests: {e}")

    def generate_reports(self):
        print("Generating dashboard reports...")
        # report_path = os.path.join(self.project_dir, 'dashboard/report.html')
        # with open(report_path, 'w') as f:
        #     f.write("<html><body><h1>AI Automation Test Report</h1><p>All tests executed successfully.</p></body></html>")
        print(f"Report generation handled by pytest-html.")
    def explore_mode(self):
        print(f"Starting Exploratory Testing on {self.url}...")
        log_path = os.path.join(self.project_dir, "dashboard/exploration_log.txt")
        os.makedirs(os.path.dirname(log_path), exist_ok=True)
        
        if not sync_playwright:
            print("WARNING: Playwright not installed. Cannot run exploratory testing.")
            with open(log_path, 'w') as log:
                log.write("Exploration aborted: Playwright not installed.\n")
            return

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=not self.headed) # Visible if headed=True
            context = browser.new_context()
            page = context.new_page()
            
            try:
                if self.username and self.password:
                    self.login(page)
                else:
                    page.goto(self.url, timeout=60000)
                
                page.wait_for_load_state('domcontentloaded', timeout=30000)
                
                with open(log_path, 'w') as log:
                    log.write(f"Exploration started at {self.url}\n")
                    
                    # Simple heuristic: Visit 5 random links/buttons
                    for i in range(5):
                        print(f"Exploration Step {i+1}...")
                        log.write(f"\nStep {i+1}: Current URL: {page.url}\n")
                        
                        # Find interactive elements
                        elements = page.query_selector_all("a, button")
                        if not elements:
                            log.write("No interactive elements found. Stopping.\n")
                            break
                            
                        # Pick one (heuristic: just the next one we haven't visited, or random)
                        import random
                        element = random.choice(elements)
                        
                        try:
                            tag = element.evaluate("el => el.tagName")
                            text = element.inner_text()
                            href = element.get_attribute("href") if tag == "A" else "N/A"
                            
                            log.write(f"Action: Clicking {tag} '{text}' (href: {href})\n")
                            print(f"Clicking {tag} '{text}'...")
                            
                            element.click(timeout=2000)
                            page.wait_for_load_state('networkidle', timeout=5000)
                            
                            # Check for errors
                            if page.status() >= 400:
                                log.write(f"ERROR: HTTP {page.status()} on {page.url}\n")
                                print(f"Found error: HTTP {page.status()}")
                                
                        except Exception as action_err:
                            log.write(f"Action Failed: {action_err}\n")
                            
            except Exception as e:
                print(f"Exploration Error: {e}")
            finally:
                browser.close()
                print(f"Exploration finished. Log saved to {log_path}")

    def heal_mode(self):
        print("Starting Self-Healing Mode...")
        if not sync_playwright:
            print("WARNING: Playwright not installed. Cannot run self-healing.")
            return

        # Placeholder for self-healing logic
        # 1. Read failed test report
        # 2. Identify broken selector
        # 3. Use AI/Playwright to find new selector
        # 4. Patch the code
        print("Scanning for broken selectors in 'pages/'...")
        # Simulating a fix
        print("No broken selectors detected (Simulation).")
