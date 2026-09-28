import os
import sys
import datetime

print("=" * 50)
print("AstraGo E2E-002 source code test")
print("=" * 50)
print("start time :", datetime.datetime.now())
print("python     :", sys.version.split()[0])
print("workdir    :", os.getcwd())
print("-" * 50)
print("files in workdir:")
for name in sorted(os.listdir(".")):
    print("  -", name)
print("-" * 50)
print("CLONE_OK")
print("SCRIPT_EXECUTED_SUCCESSFULLY")