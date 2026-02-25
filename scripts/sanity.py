#!/usr/bin/env python3
"""
Python version:  3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)]
Platform:        Windows-11-10.0.26100-SP0
Working dir:     C:\Users\USER\Desktop\AI spire\python-env-mothanaAlnuaimi

Installed packages:
  numpy: 2.4.2
  pandas: 3.0.1
  matplotlib: 3.10.8
  scipy: 1.17.1
  jupyter: 1.1.1
  ipykernel: 7.2.0
  requests: 2.32.5
  pytest: 9.0.2
  python-dotenv: 1.2.1

"""
import sys
import platform
import os
from importlib.metadata import version, PackageNotFoundError

PACKAGES = [
    "numpy",
    "pandas",
    "matplotlib",
    "scipy",
    "jupyter",
    "ipykernel",
    "requests",
    "pytest",
    "python-dotenv",
]

print(f"Python version:  {sys.version}")
print(f"Platform:        {platform.platform()}")
print(f"Working dir:     {os.getcwd()}")
print()
print("Installed packages:")
for pkg in PACKAGES:
    try:
        v = version(pkg)
        print(f"  {pkg}: {v}")
    except PackageNotFoundError:
        print(f"  {pkg}: NOT FOUND")


