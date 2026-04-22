from __future__ import annotations

import sys
from pathlib import Path


# Keeps `python main.py` working without requiring manual PYTHONPATH setup.
sys.path.insert(0, str(Path(__file__).parent / "src"))

from lch_study.app import main


if __name__ == "__main__":
    main()
