import pytest
from playwright.sync_api import expect

# Optimized Smoke Tests using SmartContext (Auto-Healing)

def test_admin___search_system_user(smart_page):
    # Workflow: Admin - Search System User
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    
    # Smart interactions
    page.smart_fill("div.oxd-input-group:has(label:text('Username')) input", "Admin")
    page.smart_click("button[type='submit']")
    
    # Verification
    expect(page.locator("div.oxd-table-card")).to_be_visible(timeout=10000)

def test_pim___add_employee(smart_page):
    # Workflow: PIM - Add Employee
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/pim/addEmployee', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    
    page.smart_fill("input[name='firstName']", "Test")
    page.smart_fill("input[name='lastName']", "User")
    page.smart_click("button[type='submit']")
    
    # Verification (Wait for success toast or profile header)
    expect(page.locator(".oxd-userdropdown-name")).to_be_visible(timeout=20000)

def test_pim___search_employee(smart_page):
    # Workflow: PIM - Search Employee
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewPimModule', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    
    # Use first child to avoid ambiguity if multiple inputs exist
    page.smart_fill("div.oxd-input-group:has(label:text('Employee Name')) input:first-child", "Test User")
    page.smart_click("button[type='submit']")
    
    # Verification
    expect(page.locator("div.oxd-table-card")).to_be_visible(timeout=10000)

def test_leave___view_leave_list(smart_page):
    # Workflow: Leave - View Leave List
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/leave/viewLeaveList', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    
    page.smart_click("button[type='submit']")
    
    # Verification
    expect(page.locator("div.oxd-table-card")).to_be_visible(timeout=10000)

def test_recruitment___view_candidates(smart_page):
    # Workflow: Recruitment - View Candidates
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/recruitment/viewCandidates', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    
    page.smart_click("button:has-text('Add')")
    
    page.smart_fill("input[name='firstName']", "Jane")
    page.smart_fill("input[name='lastName']", "Doe")
    page.smart_fill("div:has(label:text('Email')) input", "jane.doe@example.com")
    page.smart_click("button[type='submit']")
    
    # Verification
    expect(page.locator(".oxd-text--h6:has-text('Application Stage')")).to_be_visible(timeout=20000)

def test_directory___search(smart_page):
    # Workflow: Directory - Search
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/directory/viewDirectory', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    
    page.smart_fill("input[placeholder='Type for hints...']", "Peter")
    page.smart_click("button[type='submit']")
    
    # Verification
    expect(page.locator("div.oxd-grid-item")).to_be_visible(timeout=10000)

def test_buzz___post_update(smart_page):
    # Workflow: Buzz - Post Update
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/buzz/viewBuzz', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    
    page.smart_fill("textarea.oxd-buzz-post-input", "Automated Test Post")
    page.smart_click("button[type='submit']")
    
    # Verification
    expect(page.locator("p.oxd-text:has-text('Automated Test Post')").first).to_be_visible(timeout=10000)

def test_time___view_timesheets(smart_page):
    # Workflow: Time - View Timesheets
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/time/viewEmployeeTimesheet', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    expect(page.locator("h6:has-text('Timesheet')")).to_be_visible()

def test_my_info___view_details(smart_page):
    # Workflow: My Info - View Details
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewMyDetails', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    expect(page.locator("h6:has-text('Personal Details')")).to_be_visible()

def test_performance___view_reviews(smart_page):
    # Workflow: Performance - View Reviews
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/performance/searchEvaluatePerformanceReview', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    expect(page.locator("h5:has-text('Performance Review')")).to_be_visible()

def test_dashboard___view(smart_page):
    # Workflow: Dashboard - View
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    expect(page.locator("p:has-text('Time at Work')")).to_be_visible()

def test_maintenance___access(smart_page):
    # Workflow: Maintenance - Access
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/maintenance/purgeEmployee', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    
    page.smart_fill("input[name='password']", "admin123")
    page.smart_click("button[type='submit']")
    
    # Verification
    expect(page.locator("h6:has-text('Purge Employee Records')")).to_be_visible(timeout=10000)

def test_claim___view_claims(smart_page):
    # Workflow: Claim - View Claims
    page = smart_page
    page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/claim/viewAssignClaim', timeout=60000)
    page.wait_for_load_state('domcontentloaded')
    expect(page.locator("h6:has-text('Create Claim')")).to_be_visible()
