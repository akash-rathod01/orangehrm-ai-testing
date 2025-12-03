"""
Healing Page Wrapper
Wraps Playwright Page with self-healing capabilities
"""
from playwright.sync_api import Page
from utils.self_healing_engine import get_healing_engine
from utils.error_recovery import get_error_recovery
import json
import os


class HealingPage:
    """Page wrapper with self-healing capabilities"""
    
    def __init__(self, page: Page):
        self.page = page
        self.healing_engine = get_healing_engine()
        self.error_recovery = get_error_recovery()
        self.config = self._load_config()
        
    def _load_config(self):
        """Load AI configuration"""
        config_path = "utils/ai_config.json"
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                return json.load(f)
        return {"healing": {"enabled": True, "max_retries": 3}}
    
    def click(self, selector: str, **kwargs):
        """Click with self-healing"""
        if not self.config.get("healing", {}).get("enabled", True):
            return self.page.click(selector, **kwargs)
        
        def _click():
            try:
                self.page.click(selector, **kwargs)
            except Exception as e:
                # Try healing
                healed_selector = self.healing_engine.heal_selector(
                    self.page, selector, context="click"
                )
                if healed_selector:
                    self.page.click(healed_selector, **kwargs)
                    # TODO: Update test file with healed selector
                else:
                    raise e
        
        return self.error_recovery.retry_with_healing(
            _click,
            page=self.page,
            max_attempts=self.config.get("healing", {}).get("max_retries", 3)
        )
    
    def fill(self, selector: str, value: str, **kwargs):
        """Fill with self-healing"""
        if not self.config.get("healing", {}).get("enabled", True):
            return self.page.fill(selector, value, **kwargs)
        
        def _fill():
            try:
                self.page.fill(selector, value, **kwargs)
            except Exception as e:
                healed_selector = self.healing_engine.heal_selector(
                    self.page, selector, context="fill"
                )
                if healed_selector:
                    self.page.fill(healed_selector, value, **kwargs)
                else:
                    raise e
        
        return self.error_recovery.retry_with_healing(
            _fill,
            page=self.page,
            max_attempts=self.config.get("healing", {}).get("max_retries", 3)
        )
    
    def locator(self, selector: str):
        """Get locator with healing fallback"""
        try:
            return self.page.locator(selector)
        except Exception as e:
            healed_selector = self.healing_engine.heal_selector(
                self.page, selector, context="locator"
            )
            if healed_selector:
                return self.page.locator(healed_selector)
            raise e
    
    def goto(self, url: str, **kwargs):
        """Navigate with retry"""
        def _goto():
            self.page.goto(url, **kwargs)
        
        return self.error_recovery.retry_with_healing(
            _goto,
            page=self.page,
            max_attempts=3
        )
    
    def wait_for_selector(self, selector: str, **kwargs):
        """Wait for selector with healing"""
        def _wait():
            try:
                self.page.wait_for_selector(selector, **kwargs)
            except Exception as e:
                healed_selector = self.healing_engine.heal_selector(
                    self.page, selector, context="wait"
                )
                if healed_selector:
                    self.page.wait_for_selector(healed_selector, **kwargs)
                else:
                    raise e
        
        return self.error_recovery.retry_with_healing(
            _wait,
            page=self.page,
            max_attempts=self.config.get("healing", {}).get("max_retries", 3)
        )
    
    def __getattr__(self, name):
        """Delegate other methods to original page"""
        return getattr(self.page, name)
