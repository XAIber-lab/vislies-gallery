# Contributing

Contributions are made through pull requests on this GitHub repository, which is mirrored on [Hugging Face](https://huggingface.co/datasets/XAIber-lab/vislies-gallery): merged contributions are published there with the next release.
Before opening one, run `python scripts/validate.py` (Python 3, no dependencies): the same check runs automatically on every pull request.

## Add a visualization

1. Choose the id: the year of the VisLies edition and the next free number for that year (e.g., `2025-01`).
2. Add the image as `images/<id>.png`, at its original resolution.
3. Add a row to `items.csv` with all the columns described in the [README](README.md#items).
   `title`, `description`, and `file_name` are required; leave a column empty only if the information is not available.
4. In the pull request, state where the visualization comes from and confirm that it can be redistributed for research purposes.

Ids are never reused: if an item is removed, its id stays retired.

## Add metadata

To label existing items, add a source file to an existing folder in `metadata/`, or create a new folder for a new metadata type.
The format is described in [metadata/README.md](metadata/README.md).
In the pull request, describe how the labels were assigned (e.g., by whom, with which guidelines, by a model).

## Versions and releases

Contributors do not need to deal with versions: the maintainers group merged changes into releases.
Releases are numbered `vMAJOR.MINOR`:

* **Major** (`v2.0`, `v3.0`, …): the set of visualizations changes, i.e., items are added (e.g., a new VisLies edition) or removed, or the columns of `items.csv` change. The minor number restarts from 0.
* **Minor** (`v1.1`, `v1.2`, …): the visualizations stay the same, but metadata is added or corrected (a new metadata type, a new source, fixed labels), or the text of existing items is corrected.

`v1.0` contains the 130 visualizations used in the ThruVisLies paper.

To publish a release, a maintainer creates a GitHub release with a new tag following these rules (Releases → Draft a new release), listing the changes in its notes.
Publishing it starts the workflow `.github/workflows/publish.yml`, which validates the gallery, builds the Hugging Face version with `scripts/build_hf.py`, uploads it to [XAIber-lab/vislies-gallery](https://huggingface.co/datasets/XAIber-lab/vislies-gallery), and tags it there with the same tag.
The workflow needs a Hugging Face access token with write access to the XAIber-lab organization, saved as the repository secret `HF_TOKEN`.
Changes merged into `main` are published only with the next release.
If the publication fails, fix the problem on `main`, then publish the same release again from Actions → Publish release to Hugging Face → Run workflow, entering its tag.
The Hugging Face dataset card and the files published only there are in `huggingface/`: edit them here, not on Hugging Face, since each release overwrites the Hugging Face repository.
