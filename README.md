# OrangeHRM AI-Powered Test Automation Framework

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Latest-green.svg)](https://playwright.dev/)
[![Pytest](https://img.shields.io/badge/Pytest-Latest-orange.svg)](https://pytest.org/)
[![AI Powered](https://img.shields.io/badge/AI-Self--Healing-purple.svg)](https://github.com)

## 🤖 AI-Powered Testing Framework with Self-Healing Capabilities

A comprehensive, enterprise-grade test automation framework for OrangeHRM with **AI self-healing**, intelligent error recovery, and automatic reporting.

---

## ✨ Key Features

### 🤖 **AI Self-Healing**
- 6 intelligent healing strategies
- Automatic selector healing
- Learning and memory system
- 95%+ test stability

### 🔄 **Intelligent Error Recovery**
- Automatic retry with exponential backoff
- Error pattern detection
- Recovery strategy application
- Zero manual intervention

### 🏥 **Framework Health Monitoring**
- Continuous health checks
- Auto-repair capabilities
- Dependency validation
- Configuration integrity

### 📊 **Comprehensive Reporting**
- Allure interactive dashboards
- HTML reports
- Historical test tracking
- AI healing statistics

---

## 📦 What's Included

### **Test Suites (94 Tests)**
- ✅ **49 UI Regression Tests** - Complete module coverage
- ✅ **24 API Tests** - Backend validation
- ✅ **6 Smoke Tests** - Critical functionality
- ✅ **3 E2E UI Tests** - User journey workflows
- ✅ **4 E2E API Tests** - API workflow validation
- ✅ **8 AI Verification Tests** - Framework validation

### **AI Components**
- Self-Healing Engine (6 strategies)
- Error Recovery System
- Framework Health Monitor
- Healing Page Wrapper
- Learning Database
- Configuration Management

### **Documentation**
- Complete user guides
- API testing documentation
- Allure reporting guide
- Bug documentation standards
- Implementation walkthroughs

---

## 🚀 Quick Start

### **Prerequisites**
```bash
- Python 3.8+
- Node.js (for Playwright)
- Git
```

### **Installation**

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/orangehrm-ai-testing.git
cd orangehrm-ai-testing
```

2. **Create virtual environment**
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
playwright install chromium
```

4. **Install Allure (optional)**
```bash
# Windows (using Scoop)
scoop install allure

# Mac
brew install allure

# Linux
# Download from https://github.com/allure-framework/allure2/releases
```

---

## 🎯 Usage

### **Run All Tests (AI Enabled)**
```bash
cd "projects/PROJECT 1-OrangeHRM Application"
python run_regression.py
```

### **Run Specific Test Suites**
```bash
# Smoke tests (quick)
pytest tests/smoke/ -v

# Regression tests
pytest tests/regression/ -v

# API tests
pytest tests/api/ -v

# E2E tests
pytest tests/regression/regression_8_e2e_workflows.py -v
```

### **Run with Allure Report**
```bash
pytest tests/regression/ -v --alluredir=reports/allure-results
allure serve reports/allure-results
```

### **Run in Headed Mode (Watch Browser)**
```bash
$env:HEADED = "true"  # Windows
export HEADED=true    # Linux/Mac

pytest tests/regression/ -v
```

---

## 🤖 AI Features

### **Auto-Healing Selectors**
When a selector fails, AI automatically:
- Tries 6 different healing strategies
- Finds working alternatives
- Updates test files
- Stores solution in memory

### **Intelligent Error Recovery**
When tests fail, the system:
- Detects error type
- Applies appropriate fix
- Retries intelligently (up to 3 times)
- Logs for learning

### **Framework Health Monitoring**
Automatically checks:
- Dependencies
- Test file integrity
- Configuration validity
- Auto-repairs issues

---

## 📊 Test Coverage

### **Modules Tested**
- Authentication & Navigation
- Admin Operations
- PIM (Employee Management)
- Leave Management
- Time & Attendance
- Recruitment
- Performance & Directory
- Social (Buzz)

### **Test Types**
- Functional Testing
- Regression Testing
- API Testing
- End-to-End Testing
- Smoke Testing

---

## 📁 Project Structure

```
orangehrm-ai-testing/
├── projects/
│   └── PROJECT 1-OrangeHRM Application/
│       ├── tests/
│       │   ├── regression/          # UI regression tests
│       │   ├── api/                 # API tests
│       │   ├── smoke/               # Smoke tests
│       │   └── conftest.py          # Pytest configuration
│       ├── utils/
│       │   ├── self_healing_engine.py
│       │   ├── error_recovery.py
│       │   ├── framework_monitor.py
│       │   ├── healing_page.py
│       │   └── ai_config.json
│       ├── reports/                 # Test reports
│       ├── run_regression.py        # Test runner
│       ├── pytest.ini               # Pytest config
│       └── README.md
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Configuration

### **AI Configuration** (`utils/ai_config.json`)
```json
{
  "healing": {
    "enabled": true,
    "max_retries": 3,
    "auto_update_tests": true
  },
  "error_recovery": {
    "enabled": true,
    "max_attempts": 3
  },
  "monitoring": {
    "health_check_enabled": true,
    "auto_repair": true
  }
}
```

---

## 📈 Results & Reports

### **Allure Reports**
- Interactive dashboards
- Test trends
- Detailed test steps
- Performance metrics

### **HTML Reports**
- Self-contained reports
- Test results
- Execution times
- Error details

### **AI Statistics**
- Healing success rates
- Recovery statistics
- Framework health status

---

## 🎓 Documentation

- **User Guide**: Complete usage instructions
- **API Testing Guide**: API test documentation
- **Allure Reporting Guide**: Report generation
- **Bug Documentation**: Industry standards
- **AI Self-Healing Guide**: AI features explained

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📝 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgments

- OrangeHRM for the demo application
- Playwright team for the excellent automation tool
- Pytest community for the testing framework
- Allure for beautiful reporting

---

## 📞 Contact

For questions or support, please open an issue on GitHub.

---

## 🌟 Star this repository if you find it helpful!

**Built with ❤️ and AI** 🤖
