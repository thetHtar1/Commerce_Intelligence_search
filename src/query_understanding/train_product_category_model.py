"""Train a broad product-category text classifier from labeled product listings."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import ComplementNB
from sklearn.pipeline import Pipeline


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_PATH = REPO_ROOT / "data" / "raw" / "product_category_recognition" / "amazon_products_2023.parquet"
DEFAULT_MODEL_PATH = REPO_ROOT / "experiments" / "models" / "product_category" / "amazon_products_tfidf.joblib"
DEFAULT_METRICS_PATH = REPO_ROOT / "experiments" / "product_category" / "amazon_products_metrics.json"
SOURCE_REVISION = "aslan-ng/amazon_products_2023@924465b"


def _normalize_category(value: Any) -> str:
    label = str(value or "").strip()
    label = re.sub(r"^meta_", "", label, flags=re.IGNORECASE)
    label = label.replace("_", " ")
    return " ".join(label.casefold().split())


def _load_examples(path: Path, min_category_count: int) -> tuple[list[str], list[str], dict[str, int], list[str]]:
    if not path.is_file():
        raise FileNotFoundError(
            f"Category training data not found: {path}. See data/raw/product_category_recognition/README.md."
        )
    frame = pd.read_parquet(path, columns=["title", "description", "main_category"])
    frame = frame.dropna(subset=["title", "main_category"]).copy()
    frame["label"] = frame["main_category"].map(_normalize_category)
    frame["title"] = frame["title"].fillna("").astype(str)
    frame["description"] = frame["description"].fillna("").astype(str)
    frame["text"] = (frame["title"] + " " + frame["description"].str.slice(0, 3000)).str.strip()
    frame = frame[(frame["label"] != "") & (frame["text"] != "")]
    frame = frame.drop_duplicates(subset=["text", "label"])
    if frame["label"].nunique() < 2:
        raise ValueError("Training data must contain at least two distinct product categories.")
    all_counts = frame["label"].value_counts()
    rare = all_counts[all_counts < min_category_count]
    frame = frame[~frame["label"].isin(rare.index)]
    if frame["label"].nunique() < 2:
        raise ValueError("At least two categories must meet --min-category-count.")
    retained_counts = frame["label"].value_counts().sort_index().to_dict()
    return (
        frame["text"].tolist(),
        frame["label"].tolist(),
        {str(label): int(count) for label, count in retained_counts.items()},
        sorted(str(label) for label in rare.index),
    )


def train(
    data_path: Path,
    model_path: Path,
    metrics_path: Path,
    test_size: float = 0.2,
    min_category_count: int = 20,
) -> dict[str, Any]:
    texts, labels, category_counts, excluded_categories = _load_examples(data_path, min_category_count)
    x_train, x_test, y_train, y_test = train_test_split(
        texts,
        labels,
        test_size=test_size,
        random_state=42,
        stratify=labels,
    )
    model = Pipeline(
        steps=[
            (
                "tfidf",
                TfidfVectorizer(
                    lowercase=True,
                    strip_accents="unicode",
                    ngram_range=(1, 2),
                    min_df=2,
                    max_features=180_000,
                    sublinear_tf=True,
                    stop_words="english",
                ),
            ),
            ("classifier", ComplementNB(alpha=0.25, norm=True)),
        ]
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    metrics: dict[str, Any] = {
        "source": SOURCE_REVISION,
        "source_path": str(data_path.relative_to(REPO_ROOT)) if data_path.is_relative_to(REPO_ROOT) else str(data_path),
        "target": "main_category",
        "task": "broad_product_category_classification_from_product_text",
        "model": "word_tfidf_complement_nb",
        "min_category_count": min_category_count,
        "category_counts": category_counts,
        "excluded_low_frequency_categories": excluded_categories,
        "split": {"strategy": "stratified_random", "test_size": test_size, "random_state": 42},
        "examples": {"total": len(texts), "train": len(y_train), "test": len(y_test)},
        "category_count": len(set(labels)),
        "accuracy": float(accuracy_score(y_test, predictions)),
        "macro_f1": float(f1_score(y_test, predictions, average="macro", zero_division=0)),
        "weighted_f1": float(f1_score(y_test, predictions, average="weighted", zero_division=0)),
        "classification_report": classification_report(y_test, predictions, output_dict=True, zero_division=0),
        "limitations": [
            "This dataset labels broad Amazon product categories, not fine-grained product types.",
            "Product titles and descriptions differ from short shopping queries; query-level evaluation is still needed.",
            "The current split is stratified by row, not grouped by product family; near-duplicate leakage may inflate scores.",
            "This is not training on ESCI; ESCI has query-product relevance labels rather than product-category labels.",
        ],
    }
    model_path.parent.mkdir(parents=True, exist_ok=True)
    metrics_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(
        {"model": model, "source": SOURCE_REVISION, "categories": sorted(set(labels))},
        model_path,
        compress=3,
    )
    metrics_path.write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return metrics


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument("--model", type=Path, default=DEFAULT_MODEL_PATH)
    parser.add_argument("--metrics", type=Path, default=DEFAULT_METRICS_PATH)
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument("--min-category-count", type=int, default=20)
    args = parser.parse_args()
    metrics = train(args.data, args.model, args.metrics, args.test_size, args.min_category_count)
    summary = {key: metrics[key] for key in ("source", "examples", "category_count", "accuracy", "macro_f1", "weighted_f1")}
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
