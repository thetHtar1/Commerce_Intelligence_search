# ESCI and product category recognition

## What ESCI can train

The official [Amazon Shopping Queries Dataset repository](https://github.com/amazon-science/esci-data) describes query-product examples with relevance labels `E` (Exact), `S` (Substitute), `C` (Complement), and `I` (Irrelevant). Its examples include query, product ID, locale, split, and relevance label. The product file includes title, description, bullet points, brand, color, and locale. The published schema has no product-category label.

ESCI is therefore suitable for query-product relevance, substitute identification, and ranking work. It is not a directly labeled training set for predicting a product category from a shopping query.

## Category recognition path

1. Maintain a reviewed category taxonomy and aliases in `data/training/product_category_recognition/category_lexicon.csv`.
2. Use the taxonomy to normalize category mentions in queries. Prefer the longest unambiguous phrase, so `dry shampoo` maps to `dry shampoo`, while `shampoo for dry hair` maps to `shampoo` and preserves `dry hair` as an attribute.
3. To train and evaluate a category model, collect examples with explicit category labels (query text, canonical category, optional parent category). Split by query template or category phrase to measure generalization.
4. Use ESCI separately for query-product relevance. ESCI product text can suggest candidate category terms, but inferred labels must be reviewed before they enter category training data.

## Current state and limits

The baseline now loads category phrases from the CSV catalog instead of a Python constant. The catalog is a curated seed and does not claim coverage of every product type. A separate broad-category classifier has been trained from the labeled Amazon Products 2023 source documented under `data/raw/product_category_recognition/`; this source is not ESCI and is not a substitute for ESCI ranking experiments. On a stratified product-text holdout, it scored 0.862 accuracy, 0.620 macro-F1, and 0.854 weighted-F1 across 27 sufficiently represented broad categories. No category-labeled ESCI subset exists in the official schema, so a category classifier cannot be trained from ESCI labels directly.

The current category model is trained on product titles/descriptions rather than user queries, so query-level evaluation remains necessary. Its held-out split is row-stratified rather than grouped by product family, so near-duplicate leakage may inflate the scores. When ESCI is added, preserve its original train/test split and do not treat `esci_label` as a category label. Keep downloaded source files under `data/raw/esci/` and derived, reviewed examples under `data/processed/` or `data/training/` with provenance recorded.
