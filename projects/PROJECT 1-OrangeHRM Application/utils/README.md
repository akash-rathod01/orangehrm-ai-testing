# AI Self-Healing Testing Framework

This directory contains the AI-powered self-healing components for the testing framework.

## 🤖 Components

### Core Files:
- `self_healing_engine.py` - Intelligent selector healing with 6 strategies
- `error_recovery.py` - Automatic error detection and recovery
- `framework_monitor.py` - Health monitoring and auto-repair
- `healing_page.py` - Page wrapper with healing capabilities
- `ai_config.json` - AI feature configuration
- `healing_database.json` - Learning and memory storage

## ✨ Features

- **Auto-Healing Selectors**: Automatically finds working selectors when tests fail
- **Intelligent Retry**: Smart retry with different strategies
- **Framework Health**: Continuous monitoring and auto-repair
- **Learning System**: Remembers solutions and applies them
- **Zero Maintenance**: Tests fix themselves

## 🚀 Usage

AI features are enabled by default. Just run your tests:

```python
# Use healing_page fixture for maximum healing
def test_with_ai(healing_page):
    healing_page.click(".button")  # Auto-heals if selector fails
```

## 📊 Reports

- Healing activities logged in `reports/healing-logs/`
- Statistics shown at end of test runs
- Health reports available on demand

## ⚙️ Configuration

Edit `ai_config.json` to customize:
- Enable/disable features
- Adjust retry attempts
- Configure healing strategies

## 📖 Documentation

See `AI_SELF_HEALING_GUIDE.md` in artifacts for complete guide.

---

**Your tests are now intelligent and self-maintaining!** 🎉
