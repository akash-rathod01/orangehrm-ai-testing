"""
Regression Suite 6: Recruitment & Candidate Management
Tests recruitment workflows, candidate management, and job vacancy operations
"""
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.regression
@pytest.mark.regression_recruitment
class TestRecruitmentOperations:
    """Test suite for recruitment and candidate management"""

    def test_navigate_to_recruitment_module(self, page: Page):
        """Test navigation to Recruitment module"""
        page.click('.oxd-main-menu-item:has-text("Recruitment")')
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_view_candidates_list(self, page: Page):
        """Test viewing candidates list"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/recruitment/viewCandidates', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_add_candidate_form_access(self, page: Page):
        """Test accessing add candidate form"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/recruitment/viewCandidates', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Click Add button
        page.locator("button:has-text('Add')").wait_for(state='visible', timeout=10000)
        page.click("button:has-text('Add')")
        page.wait_for_timeout(3000)
        
        # Verify form fields
        expect(page.locator("input[name='firstName']")).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_add_candidate_workflow(self, page: Page):
        """Test adding a new candidate"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/recruitment/viewCandidates', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        page.locator("button:has-text('Add')").wait_for(state='visible', timeout=10000)
        page.click("button:has-text('Add')")
        page.wait_for_timeout(3000)
        
        # Fill candidate details
        page.locator("input[name='firstName']").wait_for(state='visible', timeout=10000)
        page.fill("input[name='firstName']", "Jane")
        page.wait_for_timeout(3000)
        
        page.locator("input[name='lastName']").wait_for(state='visible', timeout=10000)
        page.fill("input[name='lastName']", "Doe")
        page.wait_for_timeout(3000)
        
        page.locator("div:has(label:text('Email')) input").wait_for(state='visible', timeout=10000)
        page.fill("div:has(label:text('Email')) input", "jane.doe@example.com")
        page.wait_for_timeout(3000)
        
        # Submit form
        page.locator("button[type='submit']").wait_for(state='visible', timeout=10000)
        page.click("button[type='submit']")
        page.wait_for_timeout(3000)

    def test_view_vacancies(self, page: Page):
        """Test viewing job vacancies"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/recruitment/viewJobVacancy', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        expect(page.locator('.oxd-topbar-header-breadcrumb')).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)

    def test_candidate_search_filters(self, page: Page):
        """Test candidate search with filters"""
        page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/recruitment/viewCandidates', timeout=60000)
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(3000)
        
        # Verify search button is visible
        expect(page.locator("button[type='submit']")).to_be_visible(timeout=10000)
        page.wait_for_timeout(2000)
