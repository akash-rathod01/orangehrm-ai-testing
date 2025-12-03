"""
Framework Health Monitor
Continuous monitoring and auto-repair of testing framework
"""
import os
import json
import subprocess
from typing import Dict, List
from datetime import datetime
import importlib.util


class FrameworkMonitor:
    """Monitor and maintain framework health"""
    
    def __init__(self, project_root: str = "."):
        self.project_root = project_root
        self.health_log = []
        
    def scan_framework_health(self) -> Dict:
        """Comprehensive framework health scan"""
        print("🏥 Scanning framework health...")
        
        health_report = {
            "timestamp": datetime.now().isoformat(),
            "checks": {},
            "issues": [],
            "status": "healthy"
        }
        
        # Check 1: Dependencies
        deps_check = self._check_dependencies()
        health_report["checks"]["dependencies"] = deps_check
        if not deps_check["healthy"]:
            health_report["issues"].extend(deps_check["issues"])
        
        # Check 2: Test files integrity
        files_check = self._check_test_files()
        health_report["checks"]["test_files"] = files_check
        if not files_check["healthy"]:
            health_report["issues"].extend(files_check["issues"])
        
        # Check 3: Configuration files
        config_check = self._check_configuration()
        health_report["checks"]["configuration"] = config_check
        if not config_check["healthy"]:
            health_report["issues"].extend(config_check["issues"])
        
        # Check 4: Reports directory
        reports_check = self._check_reports_directory()
        health_report["checks"]["reports"] = reports_check
        
        # Check 5: Utils and helpers
        utils_check = self._check_utils()
        health_report["checks"]["utils"] = utils_check
        
        # Determine overall status
        if health_report["issues"]:
            health_report["status"] = "issues_found"
        
        self.health_log.append(health_report)
        return health_report
    
    def _check_dependencies(self) -> Dict:
        """Check if all required dependencies are installed"""
        required_packages = [
            "playwright",
            "pytest",
            "pytest-playwright",
            "pytest-html",
            "allure-pytest",
            "requests"
        ]
        
        missing = []
        for package in required_packages:
            spec = importlib.util.find_spec(package.replace("-", "_"))
            if spec is None:
                missing.append(package)
        
        return {
            "healthy": len(missing) == 0,
            "missing_packages": missing,
            "issues": [f"Missing package: {pkg}" for pkg in missing]
        }
    
    def _check_test_files(self) -> Dict:
        """Check test files for common issues"""
        issues = []
        test_dirs = ["tests/regression", "tests/api", "tests/smoke"]
        
        for test_dir in test_dirs:
            full_path = os.path.join(self.project_root, test_dir)
            if not os.path.exists(full_path):
                issues.append(f"Missing directory: {test_dir}")
                continue
            
            # Check for __init__.py
            init_file = os.path.join(full_path, "__init__.py")
            if not os.path.exists(init_file):
                issues.append(f"Missing __init__.py in {test_dir}")
        
        return {
            "healthy": len(issues) == 0,
            "issues": issues
        }
    
    def _check_configuration(self) -> Dict:
        """Check configuration files"""
        issues = []
        required_files = [
            "pytest.ini",
            "tests/conftest.py"
        ]
        
        for file in required_files:
            full_path = os.path.join(self.project_root, file)
            if not os.path.exists(full_path):
                issues.append(f"Missing configuration file: {file}")
        
        return {
            "healthy": len(issues) == 0,
            "issues": issues
        }
    
    def _check_reports_directory(self) -> Dict:
        """Check reports directory structure"""
        reports_dir = os.path.join(self.project_root, "reports")
        
        if not os.path.exists(reports_dir):
            os.makedirs(reports_dir, exist_ok=True)
        
        # Create subdirectories if needed
        subdirs = ["allure-results", "allure-history", "healing-logs"]
        for subdir in subdirs:
            full_path = os.path.join(reports_dir, subdir)
            if not os.path.exists(full_path):
                os.makedirs(full_path, exist_ok=True)
        
        return {
            "healthy": True,
            "issues": []
        }
    
    def _check_utils(self) -> Dict:
        """Check utils directory and files"""
        utils_dir = os.path.join(self.project_root, "utils")
        issues = []
        
        if not os.path.exists(utils_dir):
            os.makedirs(utils_dir, exist_ok=True)
            issues.append("Created missing utils directory")
        
        return {
            "healthy": True,
            "issues": issues
        }
    
    def auto_repair_issues(self, health_report: Dict) -> Dict:
        """Automatically repair detected issues"""
        print("🔧 Attempting auto-repair...")
        
        repair_results = {
            "repaired": [],
            "failed": []
        }
        
        for issue in health_report.get("issues", []):
            try:
                if "Missing package:" in issue:
                    package = issue.split(": ")[1]
                    self._install_package(package)
                    repair_results["repaired"].append(issue)
                    
                elif "Missing directory:" in issue:
                    dir_path = issue.split(": ")[1]
                    os.makedirs(os.path.join(self.project_root, dir_path), exist_ok=True)
                    repair_results["repaired"].append(issue)
                    
                elif "Missing __init__.py" in issue:
                    dir_path = issue.split(" in ")[1]
                    init_file = os.path.join(self.project_root, dir_path, "__init__.py")
                    with open(init_file, 'w') as f:
                        f.write('"""Package initialization"""\n')
                    repair_results["repaired"].append(issue)
                    
                else:
                    repair_results["failed"].append(issue)
                    
            except Exception as e:
                print(f"   ❌ Failed to repair: {issue}")
                print(f"      Error: {e}")
                repair_results["failed"].append(issue)
        
        return repair_results
    
    def _install_package(self, package: str):
        """Install missing package"""
        print(f"   📦 Installing {package}...")
        subprocess.run(["pip", "install", package], check=True)
    
    def generate_health_report(self) -> str:
        """Generate health report"""
        if not self.health_log:
            return "No health scans performed yet."
        
        latest = self.health_log[-1]
        
        report = f"""
# Framework Health Report
Generated: {latest['timestamp']}

## Overall Status: {latest['status'].upper()}

## Checks Performed:
"""
        
        for check_name, check_result in latest['checks'].items():
            status = "✅ PASS" if check_result.get('healthy', True) else "❌ FAIL"
            report += f"\n### {check_name.replace('_', ' ').title()}: {status}\n"
            
            if check_result.get('issues'):
                report += "\nIssues:\n"
                for issue in check_result['issues']:
                    report += f"- {issue}\n"
        
        if latest['issues']:
            report += f"\n## Total Issues Found: {len(latest['issues'])}\n"
            for issue in latest['issues']:
                report += f"- {issue}\n"
        else:
            report += "\n## ✅ No Issues Found - Framework is Healthy!\n"
        
        return report


# Global framework monitor instance
_framework_monitor = None

def get_framework_monitor() -> FrameworkMonitor:
    """Get or create global framework monitor instance"""
    global _framework_monitor
    if _framework_monitor is None:
        _framework_monitor = FrameworkMonitor()
    return _framework_monitor
