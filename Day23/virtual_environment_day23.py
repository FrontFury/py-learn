# Python Virtual Environment (Day 23) — Environment Check & Quick Reference
# Prepared for: Estiak Ahamed Tasin

import sys

# ==========================================
# 1. TERMINAL COMMANDS REFERENCE
# ==========================================
# Install virtualenv:
#   pip install virtualenv
#
# Create virtual environment:
#   Mac/Linux : virtualenv venv
#   Windows   : python -m venv venv
#
# Activate virtual environment:
#   Mac/Linux          : source venv/bin/activate
#   Windows PowerShell : venv\Scripts\activate
#   Windows Git Bash   : venv\Scripts\. activate
#
# Install Flask & check packages:
#   pip install Flask
#   pip freeze
#
# Deactivate virtual environment:
#   deactivate


# ==========================================
# 2. CHECK IF RUNNING INSIDE A VENV
# ==========================================
in_venv = (sys.prefix != sys.base_prefix)
print("Python Executable :", sys.executable)
print("sys.prefix        :", sys.prefix)
print("sys.base_prefix   :", sys.base_prefix)
print("Inside VirtualEnv?:", in_venv)
