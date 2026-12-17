# Data architecture

## Dataset lifecycle

- `data/raw/`: immutable source exports.
- `data/interim/`: cleaned or joined intermediate data.
- `data/processed/`: model- and evaluation-ready datasets.
- `data/synthetic/`: generated examples, clearly identified as synthetic.
- `data/labels/`: relevance judgments and annotation metadata.

Document schemas, provenance, refresh cadence, privacy constraints, and validation rules for each dataset.

## Product categories and ESCI

The V1 product category and alias seed lives in `data/training/product_category_recognition/category_lexicon.csv`. Keep it curated and review category aliases before using them as labels. The Amazon Shopping Queries Dataset (ESCI) is a query-product relevance dataset and does not contain product-category labels; see [`esci_category_training_plan.md`](esci_category_training_plan.md) before using it for category training.
