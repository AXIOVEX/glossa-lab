"""TC-131 standalone checks: run the Spec 131 test functions."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location(
    "t131", ROOT / "backend/tests/test_spec131_indus_paper_v15.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for name in sorted(n for n in dir(m) if n.startswith("test_")):
    getattr(m, name)(); print(name, "PASS")
print("TC-131-01..06: ALL PASS (TC-131-07 cascade/lanes owed)")
