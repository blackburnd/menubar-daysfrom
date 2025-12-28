"""
Pytest configuration and fixtures for menubar-daysfrom tests.
"""

import os
import sys
from pathlib import Path
from datetime import datetime, timezone

import pytest

# Add parent directory to path so we can import the main module
sys.path.insert(0, str(Path(__file__).parent.parent))
