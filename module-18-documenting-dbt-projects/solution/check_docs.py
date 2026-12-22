"""Check that stg_loans is fully documented.

Run this AFTER `dbt docs generate`. `dbt docs generate` always succeeds, even on
an undocumented model, so it can't tell you whether your work is right. This
script can: it reads the generated manifest and catalog and, for stg_loans,
reports the model description and every real column with its description, then
flags two kinds of problem:

  * a real column with no description (a gap you still need to fill), and
  * a documented name that is not a real column (usually a typo in schema.yml).

It exits 0 only when the model and all five columns are documented and no stray
names remain, so you get a clear pass/fail.

Run it:  python check_docs.py
"""

import json
import sys
from pathlib import Path

MODEL = "model.library.stg_loans"
TARGET = Path("target")


def load(name):
    path = TARGET / name
    if not path.exists():
        sys.exit(f"{path} not found. Run `dbt docs generate` first.")
    return json.loads(path.read_text())


manifest = load("manifest.json")
catalog = load("catalog.json")

node = manifest["nodes"].get(MODEL)
cat = catalog["nodes"].get(MODEL)
if node is None or cat is None:
    sys.exit(f"{MODEL} not found. Did `dbt run` and `dbt docs generate` succeed?")

# Real columns from the warehouse (lower-cased for comparison).
actual = {c.lower() for c in cat["columns"]}
# Documented columns from schema.yml: name -> description (doc blocks resolved).
documented = {
    name.lower(): (col.get("description") or "").strip()
    for name, col in node["columns"].items()
}

model_desc = (node.get("description") or "").strip()
print(f"stg_loans model description: {model_desc or '(MISSING)'}\n")
print("Columns:")

problems = 0
for col in sorted(actual):
    desc = documented.get(col, "")
    if desc:
        print(f"  [ok]   {col}: {desc.splitlines()[0]}")
    else:
        print(f"  [GAP]  {col}: no description yet")
        problems += 1

for name in sorted(documented):
    if name not in actual:
        print(f"  [????] '{name}' is documented but is not a column of stg_loans (typo?)")
        problems += 1

if not model_desc:
    print("\nThe stg_loans model itself still has no description.")
    problems += 1

if problems:
    print(f"\n{problems} issue(s) left to fix.")
    sys.exit(1)

print("\nAll five columns and the model are documented. Done.")
