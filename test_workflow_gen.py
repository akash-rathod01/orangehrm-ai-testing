from utils.ai_engine import AIAutomationEngine
import os

# Mock engine to test generation without full crawl
engine = AIAutomationEngine("https://example.com")
engine.project_dir = "projects/PROJECT_TEST_WORKFLOW"
os.makedirs(engine.project_dir, exist_ok=True)
os.makedirs(os.path.join(engine.project_dir, "tests"), exist_ok=True)

print("Testing workflow generation...")
engine.create_test_scripts()

print("Checking for test_workflows.py...")
if os.path.exists(os.path.join(engine.project_dir, "tests/test_workflows.py")):
    print("SUCCESS: test_workflows.py created.")
    with open(os.path.join(engine.project_dir, "tests/test_workflows.py"), 'r') as f:
        print(f.read())
else:
    print("FAILURE: test_workflows.py not found.")
