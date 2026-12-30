"""_sp.py - tiny helper so pipeline scripts can import paths.py from any cwd."""
import sys
from pathlib import Path

PIPELINE_DIR = Path(__file__).resolve().parents[1]
if str(PIPELINE_DIR) not in sys.path:
    sys.path.insert(0, str(PIPELINE_DIR))

import paths as SP  # noqa: E402,F401
