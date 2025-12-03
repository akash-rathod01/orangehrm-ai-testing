"""
Regression Test Execution Script
Provides easy execution of individual or consolidated regression suites
"""
import subprocess
import sys
import os
from datetime import datetime


class RegressionRunner:
    """Runner for regression test suites"""
    
    def __init__(self):
        self.base_path = "tests/regression/"
        self.report_dir = "reports"
        os.makedirs(self.report_dir, exist_ok=True)
    
    def run_suite(self, suite_name, headed=False):
        """Run a specific regression suite"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"{self.report_dir}/{suite_name}_report_{timestamp}.html"
        allure_results = f"{self.report_dir}/allure-results"
        
        cmd = [
            "pytest",
            f"{self.base_path}{suite_name}.py",
            "-v",
            f"--html={report_file}",
            "--self-contained-html",
            f"--alluredir={allure_results}"
        ]
        
        env = os.environ.copy()
        if headed:
            env["HEADED"] = "true"
        
        print(f"\n{'='*70}")
        print(f"Running: {suite_name}")
        print(f"HTML Report: {report_file}")
        print(f"Allure Results: {allure_results}")
        print(f"Headed mode: {headed}")
        print(f"{'='*70}\n")
        
        result = subprocess.run(cmd, env=env)
        
        # Generate and serve Allure report
        if result.returncode == 0:
            self.generate_allure_report(allure_results, suite_name)
        
        return result.returncode
    
    def run_all_regression(self, headed=False):
        """Run all regression suites"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"{self.report_dir}/all_regression_report_{timestamp}.html"
        allure_results = f"{self.report_dir}/allure-results"
        
        cmd = [
            "pytest",
            self.base_path,
            "-v",
            "-m", "regression",
            f"--html={report_file}",
            "--self-contained-html",
            f"--alluredir={allure_results}"
        ]
        
        env = os.environ.copy()
        if headed:
            env["HEADED"] = "true"
        
        print(f"\n{'='*70}")
        print(f"Running: ALL REGRESSION SUITES")
        print(f"HTML Report: {report_file}")
        print(f"Allure Results: {allure_results}")
        print(f"Headed mode: {headed}")
        print(f"{'='*70}\n")
        
        result = subprocess.run(cmd, env=env)
        
        # Generate and serve Allure report
        if result.returncode == 0:
            self.generate_allure_report(allure_results, "all_regression")
        
        return result.returncode
    
    def run_by_marker(self, marker, headed=False):
        """Run tests by pytest marker"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"{self.report_dir}/{marker}_report_{timestamp}.html"
        allure_results = f"{self.report_dir}/allure-results"
        
        cmd = [
            "pytest",
            self.base_path,
            "-v",
            "-m", marker,
            f"--html={report_file}",
            "--self-contained-html",
            f"--alluredir={allure_results}"
        ]
        
        env = os.environ.copy()
        if headed:
            env["HEADED"] = "true"
        
        print(f"\n{'='*70}")
        print(f"Running tests with marker: {marker}")
        print(f"HTML Report: {report_file}")
        print(f"Allure Results: {allure_results}")
        print(f"Headed mode: {headed}")
        print(f"{'='*70}\n")
        
        result = subprocess.run(cmd, env=env)
        
        # Generate and serve Allure report
        if result.returncode == 0:
            self.generate_allure_report(allure_results, marker)
        
        return result.returncode
    
    def generate_allure_report(self, allure_results, report_name):
        """Generate and automatically serve Allure report, saving timestamped copy"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create history directory if it doesn't exist
        history_dir = f"{self.report_dir}/allure-history"
        os.makedirs(history_dir, exist_ok=True)
        
        # Generate timestamped report
        timestamped_report_dir = f"{history_dir}/{report_name}_{timestamp}"
        
        print(f"\n{'='*70}")
        print(f"Generating Allure Report...")
        print(f"{'='*70}\n")
        
        # Generate Allure report with timestamp
        generate_cmd = [
            "allure",
            "generate",
            allure_results,
            "-o",
            timestamped_report_dir,
            "--clean"
        ]
        
        try:
            subprocess.run(generate_cmd, check=True)
            print(f"✅ Allure report generated and saved:")
            print(f"   📁 {timestamped_report_dir}")
            print(f"   📊 Report saved for future reference")
            print(f"   🔍 Opening latest report in browser...")
            
            # Automatically serve the report
            print(f"\n🌐 Starting Allure server...")
            print(f"📍 Report will open automatically in your browser")
            print(f"💾 This report is saved in: {timestamped_report_dir}")
            print(f"⚠️  Press Ctrl+C to stop the server and return to menu\n")
            
            serve_cmd = ["allure", "serve", allure_results]
            subprocess.run(serve_cmd)
        except FileNotFoundError:
            print("\n⚠️  Allure command-line tool not found!")
            print("📥 Install Allure:")
            print("   - Windows: scoop install allure")
            print("   - Mac: brew install allure")
            print("   - Manual: https://docs.qameta.io/allure/#_installing_a_commandline")
        except subprocess.CalledProcessError as e:
            print(f"\n❌ Error generating Allure report: {e}")
    
    def run_api_suite(self, suite_name):
        """Run a specific API test suite"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"{self.report_dir}/{suite_name}_report_{timestamp}.html"
        allure_results = f"{self.report_dir}/allure-results"
        
        cmd = [
            "pytest",
            f"tests/api/{suite_name}.py",
            "-v",
            f"--html={report_file}",
            "--self-contained-html",
            f"--alluredir={allure_results}"
        ]
        
        print(f"\n{'='*70}")
        print(f"Running API Suite: {suite_name}")
        print(f"HTML Report: {report_file}")
        print(f"Allure Results: {allure_results}")
        print(f"{'='*70}\n")
        
        result = subprocess.run(cmd)
        
        if result.returncode == 0:
            self.generate_allure_report(allure_results, suite_name)
        
        return result.returncode
    
    def run_all_api_tests(self):
        """Run all API test suites"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"{self.report_dir}/all_api_tests_report_{timestamp}.html"
        allure_results = f"{self.report_dir}/allure-results"
        
        cmd = [
            "pytest",
            "tests/api/",
            "-v",
            "-m", "api",
            f"--html={report_file}",
            "--self-contained-html",
            f"--alluredir={allure_results}"
        ]
        
        print(f"\n{'='*70}")
        print(f"Running: ALL API TEST SUITES")
        print(f"HTML Report: {report_file}")
        print(f"Allure Results: {allure_results}")
        print(f"{'='*70}\n")
        
        result = subprocess.run(cmd)
        
        if result.returncode == 0:
            self.generate_allure_report(allure_results, "all_api_tests")
        
        return result.returncode
    
    def run_everything(self, headed=False):
        """Run all UI regression and API tests"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"{self.report_dir}/complete_test_suite_report_{timestamp}.html"
        allure_results = f"{self.report_dir}/allure-results"
        
        cmd = [
            "pytest",
            "tests/",
            "-v",
            f"--html={report_file}",
            "--self-contained-html",
            f"--alluredir={allure_results}"
        ]
        
        env = os.environ.copy()
        if headed:
            env["HEADED"] = "true"
        
        print(f"\n{'='*70}")
        print(f"Running: COMPLETE TEST SUITE (UI + API)")
        print(f"HTML Report: {report_file}")
        print(f"Allure Results: {allure_results}")
        print(f"Headed mode (UI tests): {headed}")
        print(f"{'='*70}\n")
        
        result = subprocess.run(cmd, env=env)
        
        if result.returncode == 0:
            self.generate_allure_report(allure_results, "complete_test_suite")
        
        return result.returncode



def print_menu():
    """Print the menu options"""
    print("\n" + "="*70)
    print("OrangeHRM Test Suite Runner")
    print("="*70)
    print("\n📱 UI Regression Suites:")
    print("  1. Regression 1: Authentication & Core Navigation")
    print("  2. Regression 2: Admin Module Operations")
    print("  3. Regression 3: PIM Employee Management")
    print("  4. Regression 4: Leave Management")
    print("  5. Regression 5: Time & Attendance")
    print("  6. Regression 6: Recruitment")
    print("  7. Regression 7: Performance, Directory & Buzz")
    print("\n🔌 API Test Suites:")
    print("  11. API Suite 1: Authentication API")
    print("  12. API Suite 2: Employee API")
    print("  13. API Suite 3: Leave API")
    print("  14. API Suite 4: Admin API")
    print("\n📊 Consolidated Execution:")
    print("  8. Run ALL UI Regression Suites")
    print("  15. Run ALL API Test Suites")
    print("  16. Run EVERYTHING (UI + API)")
    print("\n🎯 Marker-Based Execution:")
    print("  9. Run by Custom Marker")
    print("\n  0. Exit")
    print("="*70)


def main():
    """Main execution function"""
    runner = RegressionRunner()
    
    suite_map = {
        "1": "regression_1_auth_navigation",
        "2": "regression_2_admin_operations",
        "3": "regression_3_pim_employee_mgmt",
        "4": "regression_4_leave_management",
        "5": "regression_5_time_attendance",
        "6": "regression_6_recruitment",
        "7": "regression_7_performance_directory"
    }
    
    api_suite_map = {
        "11": "test_auth_api",
        "12": "test_employee_api",
        "13": "test_leave_api",
        "14": "test_admin_api"
    }
    
    while True:
        print_menu()
        choice = input("\nEnter your choice: ").strip()
        
        if choice == "0":
            print("\nExiting...")
            break
        
        # Ask for headed mode (only for UI tests)
        if choice in suite_map or choice in ["8", "16"]:
            headed_input = input("Run in headed mode? (y/n, default=n): ").strip().lower()
            headed = headed_input == 'y'
        else:
            headed = False
        
        if choice in suite_map:
            runner.run_suite(suite_map[choice], headed)
        elif choice in api_suite_map:
            runner.run_api_suite(api_suite_map[choice])
        elif choice == "8":
            runner.run_all_regression(headed)
        elif choice == "9":
            marker = input("Enter marker name (e.g., regression_auth, api): ").strip()
            runner.run_by_marker(marker, headed)
        elif choice == "15":
            runner.run_all_api_tests()
        elif choice == "16":
            runner.run_everything(headed)
        else:
            print("\nInvalid choice. Please try again.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    # Change to project directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)
    
    # Check if running with command line arguments
    if len(sys.argv) > 1:
        runner = RegressionRunner()
        suite_arg = sys.argv[1]
        headed = "--headed" in sys.argv
        
        if suite_arg == "all":
            sys.exit(runner.run_all_regression(headed))
        elif suite_arg.startswith("regression_"):
            sys.exit(runner.run_suite(suite_arg, headed))
        else:
            print(f"Unknown suite: {suite_arg}")
            sys.exit(1)
    else:
        main()
