#!/usr/bin/env python3
import subprocess
import os
import sys

os.chdir(r'C:\Users\prabh\IdeaProjects\Test')

try:
    result = subprocess.run(['node', 'sync_runner.js'], capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    sys.exit(result.returncode)
except Exception as e:
    print(f"Error running sync script: {e}")
    sys.exit(1)
