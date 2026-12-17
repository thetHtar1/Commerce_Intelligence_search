# Product Category Recognition Seed

`category_lexicon.csv` is the V1 category-name and alias catalog used by `src/query_understanding/rule_based_baseline.py`. It includes the prior baseline categories and adds specific product types such as `dry shampoo`. The parser selects the longest matching phrase and returns its canonical category, so `dry shampoo` stays distinct from `shampoo` and `shampoo for dry hair`.

This is a curated seed catalog, not a complete product taxonomy. Add reviewed category names and aliases here instead of adding more hard-coded categories to Python. A separate broad-category text classifier is trained from the labeled product source documented in `data/raw/product_category_recognition/README.md`; the exact-phrase catalog continues to handle fine-grained types such as `dry shampoo`.

Train the broad-category baseline from the repository root with:

```bash
python src/query_understanding/train_product_category_model.py
```

The script reads the local Parquet source, holds out a stratified test split, and writes a model and metrics under `experiments/`. Low-frequency labels are excluded by default and listed in the metrics. Install the dependencies in `requirements.txt` first.

The current trained artifact uses 89,318 product rows and 27 broad categories. Its held-out product-text accuracy is 0.862, macro-F1 is 0.620, and weighted-F1 is 0.854. These are product-title/description metrics, not query-level scores; the small number of examples in some categories and the row-based split limit the result.

## ESCI data limitation

The official Amazon Shopping Queries Dataset (ESCI) provides query-product pairs, product text, and E/S/C/I relevance labels. It does not provide a product-category label column. ESCI can support query-product relevance and ranking experiments, and its text can help discover candidate category phrases for review; it cannot directly supervise a product-category classifier without separate category labels. See [`docs/esci_category_training_plan.md`](../../../docs/esci_category_training_plan.md).

## Catalog columns

- `canonical_category`: value emitted in the structured intent.
- `parent_category`: optional human-readable taxonomy parent for future hierarchy support.
- `aliases`: pipe-separated names mapped to the canonical category.

Keep labels lowercase and avoid assigning ambiguous phrases to a category without review.
