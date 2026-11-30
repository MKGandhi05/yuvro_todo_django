import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())

import os
import sys

# Ensure scoring rules dir and project root are importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())

# Auto-detect Django settings module if not already configured
if not os.environ.get('DJANGO_SETTINGS_MODULE'):
    for root, dirs, files in os.walk(os.getcwd()):
        if 'yuvro_scoring_rules' in root or '.venv' in root or 'venv' in root or '__pycache__' in root:
            continue
        if 'settings.py' in files:
            mod = os.path.relpath(root, os.getcwd()).replace(os.path.sep, '.').strip('.')
            os.environ['DJANGO_SETTINGS_MODULE'] = f"{mod}.settings" if mod else "settings"
            break

try:
    import django
    django.setup()
except Exception:
    pass

def main():
    target_task = os.environ.get("YUVRO_RUN_TASK")
    results = {}
    total_score = 0
    max_score = 10

    if not target_task or target_task == "task1":
        try:
            import test1
            res1 = test1.evaluate()
            results['task1'] = res1
            total_score += res1.get('score', 0)
        except Exception as e:
            results['task1'] = {'result': 'failed', 'score': 0, 'message': str(e)}

    if not target_task or target_task == "task2":
        try:
            import test2
            res2 = test2.evaluate()
            results['task2'] = res2
            total_score += res2.get('score', 0)
        except Exception as e:
            results['task2'] = {'result': 'failed', 'score': 0, 'message': str(e)}

    if not target_task or target_task == "task3":
        try:
            import test3
            res3 = test3.evaluate()
            results['task3'] = res3
            total_score += res3.get('score', 0)
        except Exception as e:
            results['task3'] = {'result': 'failed', 'score': 0, 'message': str(e)}

    output = {
        "tasks": results,
        "total_score": total_score,
        "max_possible_score": max_score
    }

    print(json.dumps(output, indent=2))
    sys.exit(0)

if __name__ == "__main__":
    main()
