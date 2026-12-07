#!/usr/bin/env python3
"""Export the VisLies Gallery dataset to a folder of PNG images and a metadata CSV.

Output layout:
    OUTPUT_DIR/images/<id>.png   original image files, written unchanged
    OUTPUT_DIR/items.csv         one row per item, with all the other fields

Usage:
    python scripts/export_images.py OUTPUT_DIR

The script reads the Parquet files in the data/ folder of this repository.
If they are not there, it downloads them from the Hugging Face Hub (requires huggingface_hub).
Requirements: pyarrow.
"""
import argparse
import csv
from pathlib import Path

import pyarrow.parquet as pq

REPO_ID = "XAIber-lab/vislies-gallery"


def find_parquet_files():
    local = Path(__file__).resolve().parent.parent / "data"
    files = sorted(local.glob("train-*.parquet"))
    if files:
        return files
    from huggingface_hub import snapshot_download
    root = snapshot_download(REPO_ID, repo_type="dataset", allow_patterns="data/*.parquet")
    return sorted(Path(root, "data").glob("train-*.parquet"))


def to_csv_value(value):
    if isinstance(value, list):
        return "; ".join(value)
    if hasattr(value, "isoformat"):
        return value.isoformat().replace("+00:00", "Z")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()

    images_dir = args.output_dir / "images"
    images_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    writer = None
    with open(args.output_dir / "items.csv", "w", newline="", encoding="utf-8") as f:
        for path in find_parquet_files():
            for batch in pq.ParquetFile(path).iter_batches(batch_size=100):
                for row in batch.to_pylist():
                    image = row.pop("image")
                    file_name = f"images/{row['id']}.png"
                    (args.output_dir / file_name).write_bytes(image["bytes"])
                    record = {"file_name": file_name, **{k: to_csv_value(v) for k, v in row.items()}}
                    if writer is None:
                        writer = csv.DictWriter(f, fieldnames=list(record))
                        writer.writeheader()
                    writer.writerow(record)
                    count += 1
    print(f"Exported {count} images to {images_dir} and their fields to {args.output_dir / 'items.csv'}")


if __name__ == "__main__":
    main()
