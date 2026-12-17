# Amazon Product Category Source

This directory contains the local training source used for the broad product-category classifier.

- Dataset: [`aslan-ng/amazon_products_2023`](https://huggingface.co/datasets/aslan-ng/amazon_products_2023)
- Pinned revision: `924465b`
- File: `amazon_products_2023.parquet`
- License reported by the dataset card: MIT
- Upstream file SHA-256: `9a7d142233105fd7a2c9367af64bd0575c3dab06d671a5b0312b3147f05d5b77`

The upstream dataset has product text and `main_category` labels. It is used to train broad category prediction. Fine-grained product types such as `dry shampoo` remain in the reviewed category lexicon because the source labels are broad. The downloaded Parquet file is ignored by Git; use the pinned URL in the dataset card to recreate it.

Download and verify the pinned file from the repository root with:

```bash
mkdir -p data/raw/product_category_recognition
curl -fL -o data/raw/product_category_recognition/amazon_products_2023.parquet https://huggingface.co/datasets/aslan-ng/amazon_products_2023/resolve/924465b/data/train-00000-of-00001.parquet
shasum -a 256 data/raw/product_category_recognition/amazon_products_2023.parquet
```

The SHA-256 value should match `dataset_manifest.json`.

The ESCI dataset is documented separately because it provides query-product relevance labels, not product-category labels.
