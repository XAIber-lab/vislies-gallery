# Metadata

Each folder in `metadata/` holds one metadata type, such as a chart type or the error labels of a published taxonomy.
Inside a folder, each source of labels has its own file.

```
metadata/
└── chart_type/            one folder per metadata type
    ├── README.md          required: what the type describes, its values, and how each source assigned them
    ├── values.csv         optional: the allowed values, one per row (column `value`, plus any others, e.g., `definition`)
    ├── authors.csv        one file per source
    └── <source>.csv
```

## Source files

A source file has one row per label, with the columns `id` and `value` first, followed by any other columns you need (e.g., `annotator`, `confidence`, `notes`):

```csv
id,value,annotator
2015-01,bar,GB
2015-01,area,GB
2015-02,line,MA
```

* An item with several labels has several rows; an item without labels has no rows.
* Every `id` must exist in `items.csv`; if `values.csv` exists, every `value` must be listed in it.
* Name folders and files in lowercase, with underscores (e.g., `lisnic2023_errors/authors.csv`).
  On Hugging Face, each source file becomes the configuration `<type>-<source>`.

Examples of metadata types: `chart_type`, `lisnic2023_errors` (error types of Lisnic et al., CHI 2023), `lo2022_issues` (issues of Lo et al., CGF 2022).
