"""
Optional local path setup for lib/ overrides.
By default, vnpy_ctptest and vnpy_ctp are loaded from standard pip packages.
Any existing local override directory under lib/ is prepended to sys.path.
"""
import sys
from pathlib import Path

_root = Path(__file__).resolve().parents[2]
_lib = _root / "lib"

for subdir in ("vnpy", "vnpy_ctp", "vnpy_ctptest"):
    candidate = _lib / subdir
    if candidate.is_dir():
        p = str(candidate)
        if p not in sys.path:
            sys.path.insert(0, p)
