import argparse
from utils.ai_engine import AIAutomationEngine

parser = argparse.ArgumentParser(description='AI-Enhanced Playwright Automation')
parser.add_argument('--url', type=str, required=True, help='Website URL to test')
parser.add_argument('--username', type=str, help='Login Username')
parser.add_argument('--password', type=str, help='Login Password')
parser.add_argument('--mode', type=str, choices=['generate', 'explore', 'heal', 'execute'], default='generate', help='Execution mode')
parser.add_argument('--depth', type=int, default=2, help='Crawling depth')
parser.add_argument('--scan-type', type=str, choices=['basic', 'full'], default='basic', help='Scan type (basic or full with Axe/Network)')
parser.add_argument('--headed', action='store_true', help='Run browser in headed mode (visible)')
args = parser.parse_args()

engine = AIAutomationEngine(args.url, args.username, args.password, args.depth, args.scan_type, args.headed)

if args.mode == 'explore':
    engine.explore_mode()
elif args.mode == 'heal':
    engine.heal_mode()
elif args.mode == 'execute':
    print("Skipping scan and generation. Running existing tests...")
    engine.execute_tests()
    engine.generate_reports()
    print(f"Test Execution Completed. Check the generated project folder for reports.")
else:
    engine.scan_and_crawl()
    engine.generate_framework()
    engine.create_page_objects()
    engine.create_test_scripts()
    engine.execute_tests()
    engine.generate_reports()
    print(f"Automation Testing Completed. Check the generated project folder for reports.")
