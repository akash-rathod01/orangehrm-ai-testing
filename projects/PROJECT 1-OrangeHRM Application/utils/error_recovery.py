"""
Error Recovery System
Intelligent error handling and automatic recovery
"""
import traceback
import time
from typing import Callable, Any, Optional, Dict
from datetime import datetime
from playwright.sync_api import Page, Error as PlaywrightError


class ErrorRecovery:
    """Intelligent error recovery system"""
    
    def __init__(self):
        self.recovery_log = []
        self.error_patterns = self._load_error_patterns()
        
    def _load_error_patterns(self) -> Dict:
        """Load known error patterns and their fixes"""
        return {
            "TimeoutError": {
                "strategies": ["increase_timeout", "wait_for_network", "retry_with_delay"],
                "description": "Element not found within timeout"
            },
            "ElementNotFound": {
                "strategies": ["heal_selector", "wait_longer", "scroll_to_element"],
                "description": "Element does not exist"
            },
            "ElementNotVisible": {
                "strategies": ["wait_for_visible", "scroll_to_element", "remove_overlay"],
                "description": "Element exists but not visible"
            },
            "NetworkError": {
                "strategies": ["retry_request", "wait_for_network", "check_connection"],
                "description": "Network request failed"
            },
            "StaleElementError": {
                "strategies": ["refetch_element", "wait_and_retry", "heal_selector"],
                "description": "Element reference is stale"
            }
        }
    
    def detect_error_type(self, exception: Exception) -> str:
        """Detect the type of error"""
        error_str = str(exception)
        error_type = type(exception).__name__
        
        # Check for known patterns
        if "Timeout" in error_type or "timeout" in error_str.lower():
            return "TimeoutError"
        elif "not found" in error_str.lower():
            return "ElementNotFound"
        elif "not visible" in error_str.lower():
            return "ElementNotVisible"
        elif "network" in error_str.lower() or "connection" in error_str.lower():
            return "NetworkError"
        elif "stale" in error_str.lower():
            return "StaleElementError"
        else:
            return "UnknownError"
    
    def retry_with_healing(
        self,
        func: Callable,
        page: Page = None,
        max_attempts: int = 3,
        delay: float = 1.0,
        **kwargs
    ) -> Any:
        """
        Retry a function with intelligent healing
        
        Args:
            func: Function to retry
            page: Playwright page object (for healing)
            max_attempts: Maximum retry attempts
            delay: Delay between retries
            **kwargs: Arguments to pass to function
            
        Returns:
            Function result or raises exception
        """
        last_exception = None
        
        for attempt in range(max_attempts):
            try:
                print(f"🔄 Attempt {attempt + 1}/{max_attempts}")
                result = func(**kwargs)
                
                if attempt > 0:
                    print(f"✅ Succeeded on attempt {attempt + 1}")
                    self._log_recovery("success", attempt + 1, last_exception)
                
                return result
                
            except Exception as e:
                last_exception = e
                error_type = self.detect_error_type(e)
                
                print(f"❌ Attempt {attempt + 1} failed: {error_type}")
                print(f"   Error: {str(e)[:100]}")
                
                if attempt < max_attempts - 1:
                    # Try to apply fix
                    fix_applied = self._apply_recovery_strategy(
                        error_type, page, e, **kwargs
                    )
                    
                    if fix_applied:
                        print(f"🔧 Applied fix, retrying...")
                    
                    time.sleep(delay * (attempt + 1))  # Exponential backoff
                else:
                    print(f"💥 All {max_attempts} attempts failed")
                    self._log_recovery("failed", max_attempts, e)
        
        raise last_exception
    
    def _apply_recovery_strategy(
        self,
        error_type: str,
        page: Optional[Page],
        exception: Exception,
        **kwargs
    ) -> bool:
        """Apply recovery strategy based on error type"""
        
        if error_type not in self.error_patterns:
            return False
        
        strategies = self.error_patterns[error_type]["strategies"]
        
        for strategy in strategies:
            try:
                if strategy == "increase_timeout" and page:
                    page.set_default_timeout(page.context.default_timeout * 1.5)
                    return True
                    
                elif strategy == "wait_for_network" and page:
                    page.wait_for_load_state("networkidle", timeout=10000)
                    return True
                    
                elif strategy == "retry_with_delay":
                    time.sleep(2)
                    return True
                    
                elif strategy == "heal_selector" and page:
                    # This would integrate with self-healing engine
                    return False  # Placeholder
                    
                elif strategy == "wait_for_visible" and page:
                    time.sleep(1)
                    return True
                    
                elif strategy == "scroll_to_element" and page:
                    # Scroll to make element visible
                    return False  # Placeholder
                    
            except Exception as e:
                print(f"   Strategy '{strategy}' failed: {e}")
                continue
        
        return False
    
    def _log_recovery(self, status: str, attempts: int, exception: Exception):
        """Log recovery attempt"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "status": status,
            "attempts": attempts,
            "error_type": self.detect_error_type(exception) if exception else "none",
            "error_message": str(exception)[:200] if exception else "none"
        }
        self.recovery_log.append(log_entry)
    
    def get_recovery_stats(self) -> Dict:
        """Get recovery statistics"""
        total = len(self.recovery_log)
        if total == 0:
            return {"total": 0, "success_rate": 0, "avg_attempts": 0}
        
        successful = sum(1 for log in self.recovery_log if log["status"] == "success")
        total_attempts = sum(log["attempts"] for log in self.recovery_log)
        
        return {
            "total_recoveries": total,
            "successful": successful,
            "failed": total - successful,
            "success_rate": (successful / total) * 100 if total > 0 else 0,
            "avg_attempts": total_attempts / total if total > 0 else 0
        }


# Global error recovery instance
_error_recovery = None

def get_error_recovery() -> ErrorRecovery:
    """Get or create global error recovery instance"""
    global _error_recovery
    if _error_recovery is None:
        _error_recovery = ErrorRecovery()
    return _error_recovery
