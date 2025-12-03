"""
AI Framework Verification Tests
Tests to verify all AI self-healing components are working
"""
import pytest
from playwright.sync_api import Page


class TestAIFrameworkVerification:
    """Verify AI framework is working correctly"""
    
    def test_framework_health_check(self):
        """Test 1: Verify framework health monitoring works"""
        from utils.framework_monitor import get_framework_monitor
        
        monitor = get_framework_monitor()
        health_report = monitor.scan_framework_health()
        
        assert health_report is not None
        assert "checks" in health_report
        assert "status" in health_report
        
        print("\n✅ Framework Health Check: PASSED")
        print(f"   Status: {health_report['status']}")
        print(f"   Issues Found: {len(health_report.get('issues', []))}")
    
    def test_healing_engine_initialization(self):
        """Test 2: Verify healing engine initializes correctly"""
        from utils.self_healing_engine import get_healing_engine
        
        engine = get_healing_engine()
        
        assert engine is not None
        assert hasattr(engine, 'heal_selector')
        assert hasattr(engine, 'healing_memory')
        
        stats = engine.get_healing_stats()
        assert stats is not None
        
        print("\n✅ Healing Engine Initialization: PASSED")
        print(f"   Total Healings: {stats.get('total_healings', 0)}")
        print(f"   Success Rate: {stats.get('success_rate', 0):.1f}%")
    
    def test_error_recovery_initialization(self):
        """Test 3: Verify error recovery system works"""
        from utils.error_recovery import get_error_recovery
        
        recovery = get_error_recovery()
        
        assert recovery is not None
        assert hasattr(recovery, 'retry_with_healing')
        assert hasattr(recovery, 'detect_error_type')
        
        stats = recovery.get_recovery_stats()
        assert stats is not None
        
        print("\n✅ Error Recovery Initialization: PASSED")
        print(f"   Total Recoveries: {stats.get('total_recoveries', 0)}")
    
    def test_healing_page_wrapper(self, page: Page):
        """Test 4: Verify healing page wrapper works"""
        from utils.healing_page import HealingPage
        
        healing_page = HealingPage(page)
        
        assert healing_page is not None
        assert hasattr(healing_page, 'click')
        assert hasattr(healing_page, 'fill')
        assert hasattr(healing_page, 'goto')
        
        # Test basic navigation with healing page
        healing_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        
        print("\n✅ Healing Page Wrapper: PASSED")
        print("   All healing methods available")
    
    def test_ai_configuration_loaded(self):
        """Test 5: Verify AI configuration loads correctly"""
        import json
        import os
        
        config_path = "utils/ai_config.json"
        assert os.path.exists(config_path), "AI config file missing"
        
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        assert "healing" in config
        assert "error_recovery" in config
        assert "monitoring" in config
        
        print("\n✅ AI Configuration: PASSED")
        print(f"   Healing Enabled: {config['healing']['enabled']}")
        print(f"   Max Retries: {config['healing']['max_retries']}")
    
    def test_healing_database_exists(self):
        """Test 6: Verify healing database exists"""
        import json
        import os
        
        db_path = "utils/healing_database.json"
        assert os.path.exists(db_path), "Healing database missing"
        
        with open(db_path, 'r') as f:
            database = json.load(f)
        
        assert "successful_healings" in database
        assert "failure_history" in database
        
        print("\n✅ Healing Database: PASSED")
        print(f"   Successful Healings Stored: {len(database['successful_healings'])}")
    
    def test_pytest_integration(self):
        """Test 7: Verify pytest hooks are integrated"""
        import sys
        import os
        
        conftest_path = "tests/conftest.py"
        assert os.path.exists(conftest_path), "conftest.py missing"
        
        with open(conftest_path, 'r') as f:
            content = f.read()
        
        # Check for AI integrations
        assert "healing_page" in content
        assert "framework_health_check" in content
        assert "pytest_runtest_makereport" in content
        
        print("\n✅ Pytest Integration: PASSED")
        print("   All AI hooks integrated")
    
    def test_complete_ai_workflow(self, page: Page):
        """Test 8: End-to-end AI workflow test"""
        from utils.healing_page import HealingPage
        from utils.self_healing_engine import get_healing_engine
        
        # Create healing page
        healing_page = HealingPage(page)
        
        # Navigate and perform actions
        healing_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        healing_page.fill('input[name="username"]', "Admin")
        healing_page.fill('input[name="password"]', "admin123")
        healing_page.click('button[type="submit"]')
        
        page.wait_for_timeout(3000)
        
        # Verify we're logged in
        assert "dashboard" in page.url.lower()
        
        # Check healing stats
        engine = get_healing_engine()
        stats = engine.get_healing_stats()
        
        print("\n✅ Complete AI Workflow: PASSED")
        print("   Login successful with healing page")
        print(f"   Healings during test: {stats.get('total_healings', 0)}")
