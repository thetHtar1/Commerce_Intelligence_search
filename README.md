# Commerce_Intelligence_search

AI-native e-commerce search and research platform combining LLM-based intent understanding, semantic retrieval, ML ranking, product comparison, recommendation, and adaptive shopping experiences.

An AI-native e-commerce search system that helps shoppers research, compare, and discover products without leaving the e-commerce platform.

## Problem

Online shoppers often switch between e-commerce platforms and general-purpose AI assistants when researching products. This project aims to integrate AI-powered product research directly into the e-commerce search experience.

## Core capabilities

- Natural-language shopping search
- LLM-based query understanding
- Semantic product retrieval
- ML-based product ranking
- Product comparison
- AI shopping assistant
- Research memory
- Dynamic shopping experience
- E-commerce analytics

## Technical focus

- Data Engineering
- Data Science
- Machine Learning
- LLM / AI Agents
- Information Retrieval
- Recommendation Systems
- MLOps

## Repository status

This repository is a research and engineering scaffold. It includes a rule-based query-intent baseline, a curated product-category lexicon, and a broad product-category model training workflow. Retrieval and ranking modules remain planned implementation points; a live product search catalog is not included.

## Repository layout

- `data/` — raw, intermediate, processed, synthetic, and labeled datasets.
- `notebooks/` — numbered exploration, preprocessing, query analysis, and evaluation notebooks.
- `src/` — reusable code for data, features, query understanding, retrieval, ranking, evaluation, pipelines, and monitoring.
- `warehouse/` — SQL transformations and dbt assets.
- `api/` and `frontend/` — planned search service and interface.
- `configs/`, `experiments/`, and `tests/` — configuration, experiment outputs, and tests.
- `docs/` — problem definition, architecture, retrieval, ranking, and evaluation plans.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Add source catalog data under `data/raw/`. Keep derived data under `data/interim/` and `data/processed/`, and record relevance judgments under `data/labels/`.

Currency reference data and the query-resolution training workflow are documented in [`docs/currency_data_and_training.md`](docs/currency_data_and_training.md). The CLDR-derived currency dataset is stored under `data/training/currency_resolution/`.

Product-category data and training instructions are in [`data/training/product_category_recognition/README.md`](data/training/product_category_recognition/README.md). The downloaded raw Parquet source is excluded from Git; see [`data/raw/product_category_recognition/README.md`](data/raw/product_category_recognition/README.md) to retrieve the pinned source file.

To enter a query and print its structured intent from the repository root:

```bash
python -c 'import json; from src.query_understanding.rule_based_baseline import predict_intent; query=input("Query: "); print(json.dumps(predict_intent(query), indent=2, ensure_ascii=False))'
```
