#!/usr/bin/env python3
"""Build or render the independent dual-NERO LabUtopia deployment."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[4]))
sys.path.insert(0, str(HERE.parents[1] / "src"))

from isaacsim_lab.dual_nero_scene import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
