# tests/conftest.py

import sys
import os

# Add project root to Python path so tests can import modules
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)