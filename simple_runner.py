"""
Simple runner script to execute analysis scripts
Bypasses the corrupted run_analysis.py
"""

import sys
import os

# Set up Python path
project_root = r"C:\Users\akorake\OneDrive - NVIDIA Corporation\DataScienceAssignment"
sys.path.insert(0, project_root)
os.chdir(project_root)

# Set encoding to UTF-8
os.environ['PYTHONIOENCODING'] = 'utf-8'

print("="*80)
print("BITCOIN TRADING ANALYSIS - RUNNING SCRIPTS INDIVIDUALLY")
print("="*80)
print()

scripts = [
    'scripts/data_preprocessing.py',
    'scripts/sentiment_analysis.py',
    'scripts/trader_profiling.py',
    'scripts/pattern_discovery.py',
    'scripts/strategy_insights.py'
]

for script in scripts:
    print(f"\n{'='*80}")
    print(f"EXECUTING: {script}")
    print('='*80)
    try:
        with open(script, 'r', encoding='utf-8') as f:
            code = f.read()
        exec(code, {'__name__': '__main__', '__file__': script})
        print(f"[SUCCESS] {script} completed")
    except Exception as e:
        print(f"[ERROR] {script} failed: {str(e)}")
        import traceback
        traceback.print_exc()

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)

