"""
Self-Healing Engine
Automatically heals broken selectors and updates test files
"""
import json
import os
import re
from typing import List, Dict, Optional, Tuple
from datetime import datetime
from playwright.sync_api import Page, Locator


class SelfHealingEngine:
    """Core engine for self-healing test automation"""
    
    def __init__(self, memory_file="utils/healing_database.json"):
        self.memory_file = memory_file
        self.healing_memory = self._load_memory()
        self.healing_log = []
        
    def _load_memory(self) -> Dict:
        """Load healing memory from database"""
        if os.path.exists(self.memory_file):
            with open(self.memory_file, 'r') as f:
                return json.load(f)
        return {"successful_healings": [], "selector_patterns": {}, "failure_history": []}
    
    def _save_memory(self):
        """Save healing memory to database"""
        os.makedirs(os.path.dirname(self.memory_file), exist_ok=True)
        with open(self.memory_file, 'w') as f:
            json.dump(self.healing_memory, f, indent=2)
    
    def heal_selector(self, page: Page, failed_selector: str, context: str = "") -> Optional[str]:
        """
        Attempt to heal a failed selector by finding alternatives
        
        Args:
            page: Playwright page object
            failed_selector: The selector that failed
            context: Context about what element we're looking for
            
        Returns:
            Working selector or None if healing failed
        """
        print(f"🔧 Healing selector: {failed_selector}")
        
        # Check memory for similar past healings
        past_solution = self._check_memory(failed_selector)
        if past_solution:
            if self._test_selector(page, past_solution):
                print(f"✅ Found solution in memory: {past_solution}")
                return past_solution
        
        # Try alternative selector strategies
        strategies = [
            self._try_text_based,
            self._try_role_based,
            self._try_placeholder_based,
            self._try_partial_match,
            self._try_parent_child,
            self._try_ai_discovery
        ]
        
        for strategy in strategies:
            healed_selector = strategy(page, failed_selector, context)
            if healed_selector and self._test_selector(page, healed_selector):
                print(f"✅ Healed with strategy: {strategy.__name__}")
                self._store_successful_healing(failed_selector, healed_selector, strategy.__name__)
                return healed_selector
        
        print(f"❌ Could not heal selector: {failed_selector}")
        return None
    
    def _test_selector(self, page: Page, selector: str) -> bool:
        """Test if a selector works"""
        try:
            element = page.locator(selector).first
            return element.count() > 0
        except:
            return False
    
    def _check_memory(self, selector: str) -> Optional[str]:
        """Check if we've healed this selector before"""
        for healing in self.healing_memory.get("successful_healings", []):
            if healing["original"] == selector:
                return healing["healed"]
        return None
    
    def _try_text_based(self, page: Page, selector: str, context: str) -> Optional[str]:
        """Try to find element by text content"""
        # Extract text from context or selector
        text_patterns = [
            r'text="([^"]+)"',
            r'has-text\("([^"]+)"\)',
            r':has-text\("([^"]+)"\)'
        ]
        
        for pattern in text_patterns:
            match = re.search(pattern, selector)
            if match:
                text = match.group(1)
                alternatives = [
                    f'text="{text}"',
                    f'button:has-text("{text}")',
                    f'a:has-text("{text}")',
                    f'[aria-label="{text}"]',
                    f'[title="{text}"]'
                ]
                for alt in alternatives:
                    if self._test_selector(page, alt):
                        return alt
        return None
    
    def _try_role_based(self, page: Page, selector: str, context: str) -> Optional[str]:
        """Try to find element by ARIA role"""
        role_mapping = {
            'button': ['button', 'link'],
            'input': ['textbox', 'searchbox'],
            'link': ['link'],
            'checkbox': ['checkbox'],
            'radio': ['radio']
        }
        
        for element_type, roles in role_mapping.items():
            if element_type in selector.lower():
                for role in roles:
                    alt = f'role={role}'
                    if self._test_selector(page, alt):
                        return alt
        return None
    
    def _try_placeholder_based(self, page: Page, selector: str, context: str) -> Optional[str]:
        """Try to find input by placeholder"""
        placeholder_match = re.search(r'placeholder[=:]"([^"]+)"', selector)
        if placeholder_match:
            placeholder = placeholder_match.group(1)
            alt = f'[placeholder="{placeholder}"]'
            if self._test_selector(page, alt):
                return alt
        return None
    
    def _try_partial_match(self, page: Page, selector: str, context: str) -> Optional[str]:
        """Try partial class or ID matches"""
        # Extract class or ID
        class_match = re.search(r'\.([a-zA-Z0-9_-]+)', selector)
        id_match = re.search(r'#([a-zA-Z0-9_-]+)', selector)
        
        if class_match:
            class_name = class_match.group(1)
            alt = f'[class*="{class_name}"]'
            if self._test_selector(page, alt):
                return alt
        
        if id_match:
            id_name = id_match.group(1)
            alt = f'[id*="{id_name}"]'
            if self._test_selector(page, alt):
                return alt
        
        return None
    
    def _try_parent_child(self, page: Page, selector: str, context: str) -> Optional[str]:
        """Try to find element through parent-child relationship"""
        # This is a simplified version
        # In production, you'd analyze the DOM structure
        return None
    
    def _try_ai_discovery(self, page: Page, selector: str, context: str) -> Optional[str]:
        """Use AI to discover element (placeholder for future AI integration)"""
        # Future: Use computer vision or LLM to find elements
        # For now, try common patterns
        common_patterns = [
            'button[type="submit"]',
            'button[type="button"]',
            'input[type="text"]',
            'input[type="password"]',
            'a.btn',
            '.button',
            '[role="button"]'
        ]
        
        for pattern in common_patterns:
            if self._test_selector(page, pattern):
                return pattern
        
        return None
    
    def _store_successful_healing(self, original: str, healed: str, strategy: str):
        """Store successful healing in memory"""
        healing_record = {
            "original": original,
            "healed": healed,
            "strategy": strategy,
            "timestamp": datetime.now().isoformat(),
            "success_count": 1
        }
        
        # Check if already exists
        for record in self.healing_memory.get("successful_healings", []):
            if record["original"] == original and record["healed"] == healed:
                record["success_count"] += 1
                record["last_used"] = datetime.now().isoformat()
                self._save_memory()
                return
        
        self.healing_memory.setdefault("successful_healings", []).append(healing_record)
        self._save_memory()
        
        self.healing_log.append({
            "action": "heal",
            "original": original,
            "healed": healed,
            "timestamp": datetime.now().isoformat()
        })
    
    def update_test_file(self, file_path: str, old_selector: str, new_selector: str) -> bool:
        """
        Update test file with healed selector
        
        Args:
            file_path: Path to test file
            old_selector: Original selector
            new_selector: Healed selector
            
        Returns:
            True if update successful
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Escape special regex characters
            escaped_old = re.escape(old_selector)
            
            # Replace the selector
            updated_content = content.replace(old_selector, new_selector)
            
            if updated_content != content:
                # Create backup
                backup_path = f"{file_path}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                with open(backup_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                # Write updated content
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(updated_content)
                
                print(f"✅ Updated test file: {file_path}")
                print(f"   Old: {old_selector}")
                print(f"   New: {new_selector}")
                print(f"   Backup: {backup_path}")
                
                self.healing_log.append({
                    "action": "update_file",
                    "file": file_path,
                    "old_selector": old_selector,
                    "new_selector": new_selector,
                    "timestamp": datetime.now().isoformat()
                })
                
                return True
            
            return False
            
        except Exception as e:
            print(f"❌ Error updating test file: {e}")
            return False
    
    def get_healing_stats(self) -> Dict:
        """Get statistics about healing operations"""
        return {
            "total_healings": len(self.healing_memory.get("successful_healings", [])),
            "recent_healings": len(self.healing_log),
            "success_rate": self._calculate_success_rate(),
            "most_used_strategy": self._get_most_used_strategy()
        }
    
    def _calculate_success_rate(self) -> float:
        """Calculate healing success rate"""
        total = len(self.healing_memory.get("failure_history", [])) + len(self.healing_memory.get("successful_healings", []))
        if total == 0:
            return 0.0
        successful = len(self.healing_memory.get("successful_healings", []))
        return (successful / total) * 100
    
    def _get_most_used_strategy(self) -> str:
        """Get the most successful healing strategy"""
        strategies = {}
        for healing in self.healing_memory.get("successful_healings", []):
            strategy = healing.get("strategy", "unknown")
            strategies[strategy] = strategies.get(strategy, 0) + 1
        
        if not strategies:
            return "none"
        
        return max(strategies, key=strategies.get)
    
    def generate_healing_report(self) -> str:
        """Generate a report of healing activities"""
        stats = self.get_healing_stats()
        
        report = f"""
# Self-Healing Report
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Statistics
- Total Successful Healings: {stats['total_healings']}
- Recent Healings (this session): {stats['recent_healings']}
- Success Rate: {stats['success_rate']:.1f}%
- Most Used Strategy: {stats['most_used_strategy']}

## Recent Healing Activity
"""
        
        for log in self.healing_log[-10:]:  # Last 10 activities
            report += f"\n- {log['timestamp']}: {log['action']}"
            if log['action'] == 'heal':
                report += f"\n  Original: {log['original']}"
                report += f"\n  Healed: {log['healed']}"
        
        return report


# Global healing engine instance
_healing_engine = None

def get_healing_engine() -> SelfHealingEngine:
    """Get or create global healing engine instance"""
    global _healing_engine
    if _healing_engine is None:
        _healing_engine = SelfHealingEngine()
    return _healing_engine
