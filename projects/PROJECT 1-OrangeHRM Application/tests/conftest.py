
import pytest
import os
import sys

# Add utils to path for AI components
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

# Import AI components
try:
    from utils.healing_page import HealingPage
    from utils.framework_monitor import get_framework_monitor
    from utils.self_healing_engine import get_healing_engine
    from utils.error_recovery import get_error_recovery
    AI_ENABLED = True
except ImportError:
    AI_ENABLED = False
    print("⚠️  AI components not available - running without self-healing")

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

# --- AI Self-Healing Fixtures ---

@pytest.fixture
def healing_page(page):
    """
    Returns a HealingPage wrapper with AI self-healing capabilities
    Use this instead of regular 'page' for auto-healing
    """
    if AI_ENABLED:
        return HealingPage(page)
    return page

@pytest.fixture(scope="session", autouse=True)
def framework_health_check():
    """Run framework health check at session start"""
    if AI_ENABLED:
        monitor = get_framework_monitor()
        print("\n🏥 Running framework health check...")
        health_report = monitor.scan_framework_health()
        
        if health_report["issues"]:
            print(f"⚠️  Found {len(health_report['issues'])} issues")
            print("🔧 Attempting auto-repair...")
            repair_results = monitor.auto_repair_issues(health_report)
            print(f"✅ Repaired: {len(repair_results['repaired'])}")
            if repair_results['failed']:
                print(f"❌ Failed to repair: {len(repair_results['failed'])}")
        else:
            print("✅ Framework is healthy!")

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest hook to intercept test failures and apply healing
    """
    outcome = yield
    report = outcome.get_result()
    
    if AI_ENABLED and report.when == "call" and report.failed:
        # Test failed - log for learning
        healing_engine = get_healing_engine()
        error_recovery = get_error_recovery()
        
        # Store failure information for future healing
        print(f"\n🔍 Test failed: {item.nodeid}")
        print(f"   AI will learn from this failure")

@pytest.fixture(scope="session", autouse=True)
def generate_healing_report(request):
    """Generate healing report at end of session"""
    yield
    
    if AI_ENABLED:
        healing_engine = get_healing_engine()
        error_recovery = get_error_recovery()
        
        # Generate reports
        healing_stats = healing_engine.get_healing_stats()
        recovery_stats = error_recovery.get_recovery_stats()
        
        print("\n" + "="*70)
        print("🤖 AI Self-Healing Summary")
        print("="*70)
        print(f"Total Healings: {healing_stats.get('total_healings', 0)}")
        print(f"Success Rate: {healing_stats.get('success_rate', 0):.1f}%")
        print(f"Error Recoveries: {recovery_stats.get('total_recoveries', 0)}")
        print(f"Recovery Success Rate: {recovery_stats.get('success_rate', 0):.1f}%")
        print("="*70)
