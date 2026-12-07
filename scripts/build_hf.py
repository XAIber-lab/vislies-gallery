#!/usr/bin/env python3
"""Build the Hugging Face release of the gallery from this repository.

    python scripts/build_hf.py HF_DATASET_DIR

Writes, inside HF_DATASET_DIR (an empty folder, or a local clone of XAIber-lab/vislies-gallery on Hugging Face):
  * the files in huggingface/: dataset card (README.md), .gitattributes, and scripts/export_images.py;
  * data/train-00000-of-00001.parquet: one row per item, with the image embedded;
  * metadata/<type>/<source>.parquet: each metadata source file, converted to Parquet,
    together with the README.md and values.csv of its folder;
  * the `configs` block of README.md: one configuration for the items ("default")
    and one for each metadata source file ("<type>-<source>").
Requirements: datasets (pip install datasets).
"""
import csv
import shutil
import sys
from pathlib import Path

from datasets import Dataset, Features, Image, Value

ROOT = Path(__file__).resolve().parent.parent


def main(out):
    shutil.copytree(ROOT / "huggingface", out, dirs_exist_ok=True)
    with open(ROOT / "items.csv", newline="", encoding="utf-8") as f:
        items = list(csv.DictReader(f))
    features = Features({"id": Value("string"), "image": Image(), "year": Value("int32"), "title": Value("string"),
                         "caption": Value("string"), "lies_trick": Value("string"), "description": Value("string"),
                         "image_url": Value("string")})
    rows = [{"id": r["id"], "image": {"bytes": (ROOT / r["file_name"]).read_bytes(), "path": f"{r['id']}.png"},
             "year": int(r["year"]), "title": r["title"], "caption": r["caption"], "lies_trick": r["lies_trick"],
             "description": r["description"], "image_url": r["image_url"]} for r in items]
    data_dir = out / "data"
    if data_dir.exists():
        shutil.rmtree(data_dir)
    data_dir.mkdir(parents=True)
    Dataset.from_list(rows, features=features).to_parquet(data_dir / "train-00000-of-00001.parquet", batch_size=50)

    configs = ["configs:", "- config_name: default", "  default: true", "  data_files:",
               "  - split: train", "    path: data/train-*.parquet"]
    if (out / "metadata").exists():
        shutil.rmtree(out / "metadata")
    for folder in sorted(p for p in (ROOT / "metadata").iterdir() if p.is_dir()):
        target = out / "metadata" / folder.name
        target.mkdir(parents=True)
        for extra in ["README.md", "values.csv"]:
            if (folder / extra).is_file():
                shutil.copy2(folder / extra, target / extra)
        for source in sorted(p for p in folder.glob("*.csv") if p.name != "values.csv"):
            with open(source, newline="", encoding="utf-8") as f:
                labels = list(csv.DictReader(f))
            Dataset.from_list(labels).to_parquet(target / f"{source.stem}.parquet")
            configs += [f"- config_name: {folder.name}-{source.stem}", "  data_files:",
                        "  - split: train", f"    path: metadata/{folder.name}/{source.stem}.parquet"]

    readme = out / "README.md"
    text = readme.read_text(encoding="utf-8")
    _, front, body = text.split("---\n", 2)
    kept, skipping = [], False
    for line in front.splitlines():
        if line.startswith("configs:"):
            skipping = True
            continue
        if skipping and (line.startswith(" ") or line.startswith("-")):
            continue
        skipping = False
        kept.append(line)
    readme.write_text("---\n" + "\n".join(kept + configs) + "\n---\n" + body, encoding="utf-8")
    print(f"Built {len(rows)} items and {len(configs) // 4 - 1} metadata configurations in {out}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]).expanduser().resolve())
