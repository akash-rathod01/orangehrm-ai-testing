import os
import requests

print("Testing file creation...")
try:
    os.makedirs('projects/test_project', exist_ok=True)
    print("File creation successful.")
except Exception as e:
    print(f"File creation failed: {e}")

print("Testing network...")
try:
    response = requests.get('https://example.com', timeout=5)
    print(f"Network successful. Status: {response.status_code}")
except Exception as e:
    print(f"Network failed: {e}")
