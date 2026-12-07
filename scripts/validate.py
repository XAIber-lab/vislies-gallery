#!/usr/bin/env python3
"""Check that the gallery is consistent. Run it before opening a pull request:

    python scripts/validate.py

Checks:
  * items.csv: required columns, unique ids in the form YYYY-NN, year matching the id,
    required fields filled in, and an image at images/<id>.png for each item;
  * images/: no image without an item;
  * metadata/<type>/: a README.md, at least one source file, ids that exist in items.csv,
    and, if values.csv is present, only values listed there.
Uses only the Python standard library.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["id", "year", "title", "description", "file_name"]
COLUMNS = ["id", "year", "title", "caption", "lies_trick", "description", "image_url", "file_name"]
errors = []


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames or [], list(reader)


header, items = read_csv(ROOT / "items.csv")
if header != COLUMNS:
    errors.append(f"items.csv: columns must be {COLUMNS}, found {header}")
ids = set()
for n, row in enumerate(items, start=2):
    item_id = row.get("id", "")
    if not re.fullmatch(r"\d{4}-\d{2}", item_id):
        errors.append(f"items.csv line {n}: id '{item_id}' is not in the form YYYY-NN")
    if item_id in ids:
        errors.append(f"items.csv line {n}: duplicate id '{item_id}'")
    ids.add(item_id)
    if row.get("year") != item_id[:4]:
        errors.append(f"items.csv line {n}: year '{row.get('year')}' does not match id '{item_id}'")
    for col in REQUIRED:
        if not (row.get(col) or "").strip():
            errors.append(f"items.csv line {n}: '{col}' is empty")
    if row.get("file_name") != f"images/{item_id}.png":
        errors.append(f"items.csv line {n}: file_name must be images/{item_id}.png")
    elif not (ROOT / row["file_name"]).is_file():
        errors.append(f"items.csv line {n}: missing image {row['file_name']}")

for image in sorted((ROOT / "images").iterdir()):
    if image.name.startswith("."):
        continue
    if image.suffix != ".png" or image.stem not in ids:
        errors.append(f"images/{image.name}: no matching item in items.csv (images must be PNG named <id>.png)")

for folder in sorted(p for p in (ROOT / "metadata").iterdir() if p.is_dir()):
    name = f"metadata/{folder.name}"
    if not (folder / "README.md").is_file():
        errors.append(f"{name}: missing README.md")
    allowed = None
    if (folder / "values.csv").is_file():
        vheader, vrows = read_csv(folder / "values.csv")
        if "value" not in vheader:
            errors.append(f"{name}/values.csv: missing 'value' column")
        allowed = {r.get("value") for r in vrows}
    sources = sorted(p for p in folder.glob("*.csv") if p.name != "values.csv")
    if not sources:
        errors.append(f"{name}: no source file (<source>.csv with columns id,value)")
    for source in sources:
        sheader, srows = read_csv(source)
        if sheader[:2] != ["id", "value"]:
            errors.append(f"{name}/{source.name}: the first two columns must be id,value")
            continue
        for n, row in enumerate(srows, start=2):
            if row["id"] not in ids:
                errors.append(f"{name}/{source.name} line {n}: unknown id '{row['id']}'")
            if not row["value"].strip():
                errors.append(f"{name}/{source.name} line {n}: empty value")
            elif allowed is not None and row["value"] not in allowed:
                errors.append(f"{name}/{source.name} line {n}: value '{row['value']}' is not in values.csv")

if errors:
    print(f"{len(errors)} problem(s) found:")
    print("\n".join(f"  - {e}" for e in errors))
    sys.exit(1)
print(f"OK: {len(items)} items, {sum(1 for p in (ROOT / 'metadata').iterdir() if p.is_dir())} metadata types")
