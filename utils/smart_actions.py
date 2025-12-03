from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
import re

class SmartContext:
    """
    A wrapper around Playwright's Page object to provide auto-healing capabilities.
    """
    def __init__(self, page: Page):
        self.page = page

    def __getattr__(self, name):
        """Delegate all other method calls to the original Page object."""
        return getattr(self.page, name)

    def _heal_selector(self, selector: str, action: str) -> str:
        """
        Attempt to heal a broken selector using heuristics.
        """
        print(f"⚠️  Selector failed: '{selector}'. Attempting to heal...")
        
        # Strategy 1: Extract text from selector (e.g., "text='Save'" or ":has-text('Save')")
        text_match = re.search(r"text=['\"](.*?)['\"]", selector) or re.search(r":has-text\(['\"](.*?)['\"]\)", selector)
        if text_match:
            text = text_match.group(1)
            print(f"🩹  Healing Strategy 1: Trying by text content '{text}'")
            try:
                # Try to find by text
                new_selector = f"text={text}"
                self.page.wait_for_selector(new_selector, timeout=2000)
                print(f"✅  Healed! New selector: '{new_selector}'")
                return new_selector
            except:
                pass

        # Strategy 2: Extract ID or Class if present (simple heuristic)
        # e.g., "button#save-btn" -> "#save-btn"
        if "#" in selector and not selector.startswith("#"):
            parts = selector.split("#")
            if len(parts) > 1:
                id_selector = f"#{parts[-1].split(' ')[0]}" # simplistic
                print(f"🩹  Healing Strategy 2: Trying by ID '{id_selector}'")
                try:
                    self.page.wait_for_selector(id_selector, timeout=2000)
                    print(f"✅  Healed! New selector: '{id_selector}'")
                    return id_selector
                except:
                    pass

        print(f"❌  Could not heal selector: '{selector}'")
        return selector # Return original to let it fail naturally if healing failed

    def smart_click(self, selector: str, **kwargs):
        """
        Attempt to click with auto-healing.
        """
        try:
            self.page.click(selector, **kwargs)
        except PlaywrightTimeoutError:
            new_selector = self._heal_selector(selector, "click")
            self.page.click(new_selector, **kwargs)

    def smart_fill(self, selector: str, value: str, **kwargs):
        """
        Attempt to fill with auto-healing.
        """
        try:
            self.page.fill(selector, value, **kwargs)
        except PlaywrightTimeoutError:
            new_selector = self._heal_selector(selector, "fill")
            self.page.fill(new_selector, value, **kwargs)
