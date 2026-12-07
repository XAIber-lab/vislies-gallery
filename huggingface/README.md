---
license: cc-by-nc-4.0
language:
- en
pretty_name: VisLies Gallery
size_categories:
- n<1K
task_categories:
- image-classification
- image-text-to-text
tags:
- visualization
- misinformation
- misleading-visualizations
- multimodal
configs:
- config_name: default
  default: true
  data_files:
  - split: train
    path: data/train-*.parquet
---

# VisLies Gallery

A structured version of the [VisLies](https://www.vislies.org) gallery: misleading visualizations collected by the IEEE VIS community at the VisLies events since 2015.
It currently contains 130 visualizations from the 2015 to 2024 editions.

It was built for the paper [*ThruVisLies: Assessing How Multimodal LLMs Attribute Rhetoric and Authorial Intent in Misleading Visualizations*](https://arxiv.org/abs/2604.01181), whose supplemental material is at [github.com/XAIber-lab/ThruVisLies](https://github.com/XAIber-lab/ThruVisLies).

## GitHub and Hugging Face

This repository mirrors [github.com/XAIber-lab/vislies-gallery](https://github.com/XAIber-lab/vislies-gallery), which is the main repository.
Every release published on GitHub is uploaded automatically here with the same tag, so contributions merged on GitHub reach Hugging Face with the next release.
To contribute new visualizations or metadata, or to report a problem, please open a pull request or an issue on GitHub, not here: any direct change to this repository is overwritten by the next release.

## Usage

```python
from datasets import load_dataset

ds = load_dataset("XAIber-lab/vislies-gallery", split="train")
ds[0]["image"]  # PIL image
```

To save the images as PNG files:

```python
for row in ds:
    row["image"].save(f"{row['id']}.png")
```

To export the dataset as a folder of PNG images with an `items.csv` of the other fields, run [`scripts/export_images.py`](https://huggingface.co/datasets/XAIber-lab/vislies-gallery/blob/main/scripts/export_images.py), which needs only `pyarrow` and writes the original image files unchanged.
Its argument is the output folder, `vislies-gallery-export` in the example below:

```bash
python scripts/export_images.py vislies-gallery-export
```

If you downloaded only the script, it fetches the data from the Hub (requires `huggingface_hub`).

## Fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Identifier in the form `YYYY-NN`: year of the VisLies edition and progressive number |
| `image` | image | The visualization at its original resolution, converted to PNG |
| `year` | int | Year of the VisLies edition |
| `title` | string | Title of the gallery entry; entries with several visualizations share the same title |
| `caption` | string | Short description of what the visualization shows |
| `lies_trick` | string | How the visualization misleads |
| `description` | string | Full text of the gallery entry |
| `image_url` | string | Original location of the image |

All the fields come from vislies.org.
Metadata such as chart types or error labels will be added as separate configurations, one per source, which can be joined with the items on `id`.

## Versions

Releases are numbered `vMAJOR.MINOR` and tagged on this repository: a new major version adds or removes visualizations, a new minor version adds or corrects metadata.
`v1.0` contains the 130 visualizations used in the ThruVisLies paper.
To load a specific version, pass its tag as `revision`:

```python
ds = load_dataset("XAIber-lab/vislies-gallery", split="train", revision="v1.0")
```

The full versioning rules are in the [GitHub repository](https://github.com/XAIber-lab/vislies-gallery#versions).

## License and rights

The structure and the metadata are released under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
The images and texts of the gallery remain the property of their authors and of vislies.org, and are shared for research purposes only.
To request the removal of an item, please open an issue on GitHub.

## Citation

This dataset was built for the paper below; if you use it, please cite:

```bibtex
@misc{blasilli2026thruvisliesassessing,
      title={ThruVisLies: Assessing How Multimodal LLMs Attribute Rhetoric and Authorial Intent in Misleading Visualizations},
      author={Graziano Blasilli and Marco Angelini},
      year={2026},
      eprint={2604.01181},
      archivePrefix={arXiv},
      primaryClass={cs.HC},
      url={https://arxiv.org/abs/2604.01181},
}
```
