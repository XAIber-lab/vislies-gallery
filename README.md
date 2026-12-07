# VisLies Gallery Dataset

A structured version of the [VisLies](https://www.vislies.org) gallery: misleading visualizations collected by the IEEE VIS community at the VisLies events since 2015.
It currently contains 130 visualizations from the 2015 to 2024 editions, and it is open to contributions: new visualizations from future editions and new metadata, such as chart types or error labels from published taxonomies.

The gallery content comes from vislies.org; this repository organizes it so that it can be analyzed and extended.

## GitHub and Hugging Face

The dataset is mirrored on Hugging Face as [XAIber-lab/vislies-gallery](https://huggingface.co/datasets/XAIber-lab/vislies-gallery).
This GitHub repository is the main one: every release published here is uploaded automatically to Hugging Face with the same tag, so contributions merged on GitHub reach Hugging Face with the next release.
Please open issues and pull requests here, not on Hugging Face, where any direct change is overwritten by the next release.

## Contents

```
items.csv             one row per visualization
images/<id>.png       the visualizations at their original resolution, converted to PNG
metadata/             additional labels, one folder per metadata type (see metadata/README.md)
scripts/validate.py   consistency checks, also run on every pull request
scripts/build_hf.py   builds the Hugging Face release
huggingface/          dataset card and files published only on Hugging Face
```

## Items

| Column | Description |
|---|---|
| `id` | Identifier in the form `YYYY-NN`: year of the VisLies edition and progressive number |
| `year` | Year of the VisLies edition |
| `title` | Title of the gallery entry; entries with several visualizations share the same title |
| `caption` | Short description of what the visualization shows |
| `lies_trick` | How the visualization misleads |
| `description` | Full text of the gallery entry |
| `image_url` | Original location of the image |
| `file_name` | Path of the image in this repository |

All the fields come from vislies.org.

## Metadata

Labels are stored apart from the items, in `metadata/<type>/`, with one file per source and one row per label.
New metadata types and new sources can thus be added without changing existing files.
See [metadata/README.md](metadata/README.md) for the format.

## Usage

```python
import pandas as pd

items = pd.read_csv("items.csv", dtype=str)
```

To load the dataset with the images embedded, use the Hugging Face release:

```python
from datasets import load_dataset

ds = load_dataset("XAIber-lab/vislies-gallery", split="train")
```

## Versions

Releases are numbered `vMAJOR.MINOR`:

* **Major** (`v2.0`, `v3.0`, …): the set of visualizations changes, i.e., items are added (e.g., a new VisLies edition) or removed, or the columns of `items.csv` change. The minor number restarts from 0.
* **Minor** (`v1.1`, `v1.2`, …): the visualizations stay the same, but metadata is added or corrected (a new metadata type, a new source, fixed labels), or the text of existing items is corrected.

`v1.0` contains the 130 visualizations used in the ThruVisLies paper.
Each release published on GitHub is uploaded automatically to Hugging Face with the same tag; changes merged into `main` are published with the next release.
To load a specific version from Hugging Face, pass its tag as `revision`:

```python
ds = load_dataset("XAIber-lab/vislies-gallery", split="train", revision="v1.0")
```

## Contributing

New visualizations and metadata are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).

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

## License and rights

The structure, the metadata, and the code of this repository are released under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
The images and texts of the gallery remain the property of their authors and of vislies.org, and are shared for research purposes only.
To request the removal of an item, please open an issue.
