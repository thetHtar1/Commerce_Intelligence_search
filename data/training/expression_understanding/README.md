# E-commerce Query Expression Dataset — Seed v1

## Files
- `expression_lexicon.csv`: candidate expression vocabulary and typical contextual meanings.
- `contextual_query_examples.csv`: constructed queries with span-level JSON annotations.
- `contextual_query_examples.jsonl`: the same examples in JSON Lines format; `expression_annotations` is a native JSON array.
- `operator_phrase_lexicon.csv`: curated English numeric-bound and range phrases mapped to canonical operators, plus soft-preference markers.
- `operator_phrase_examples.csv` and `.jsonl`: expected structured-intent outputs for every catalog phrase and regression case.
- `operator_phrase_manifest.json`: catalog and example counts and provenance.
- [`../../../docs/label_guide.md`](../../../docs/label_guide.md): finalized V1 annotation labels and their projection to the query-intent object.

## Intended use
This is a starter dataset for contextual query expression classification and extraction in e-commerce search. It complements Amazon ESCI and Wayfair WANDS; it does not replace their query-product relevance judgments.

See [`../../../docs/expression_understanding_nlu_audit.md`](../../../docs/expression_understanding_nlu_audit.md) for the current schema/coverage audit against query-level NLU requirements. No query rows were added or changed during that audit.

## Data provenance
All query examples are constructed seed examples, not real customer search logs. The vocabulary is a curated starting list, not exhaustive. All annotations require human review before being treated as gold-standard labels.

## Validation and splits

Run `python src/query_understanding/validate_dataset.py` from the repository root to check duplicate expressions and queries, annotation fields and spans, label/operator values, and CSV/JSONL consistency.

Rebuild and check the operator phrase cases with:

```bash
python src/query_understanding/build_operator_dataset.py
python src/query_understanding/validate_operator_dataset.py
```

The operator catalog is English-focused and curated, not a complete list of every possible paraphrase. Its mappings follow the V1 conventions documented in [`../../../docs/label_guide.md`](../../../docs/label_guide.md); add a new phrase together with its canonical mapping and expected-output example.

Run `python src/query_understanding/split_dataset.py` to create deterministic 70/15/15 train, validation, and test files under `data/processed/expression_understanding/v1/`. Rows are grouped by delexicalized query template so one template group stays in one split. The resulting partitions are provisional until the seed annotations have been reviewed.

## Labels
- `hard_constraint`: mandatory condition or explicit bound.
- `soft_preference`: ranking preference without a strict threshold.
- `product_attribute`: product property/specification; hard/soft status may remain unresolved.
- `negation`: explicit exclusion or absence requirement.
- `comparison`: relative comparison, similarity or substitute intent.
- `ambiguous_expression`: underspecified or context-dependent meaning.

## Critical annotation rules
1. Label expression spans in context, not isolated tokens.
2. `lightweight laptop` is an attribute; `I prefer a lightweight laptop` is a soft preference; `must be lightweight` is a hard requirement.
3. `under $500` is usually a hard cap; `I prefer laptops under $500` is a preferred cap.
4. Subjective terms such as `affordable`, `good`, `best`, and `reasonable` do not imply numeric thresholds.
5. Numeric operators need target, value and unit. Do not label `at least` without its target/value context.
6. Negation scope matters. `non-stick pan` is a positive product attribute, not a query-level exclusion.
7. Do not infer missing requirements, budgets, units, certifications or product properties.
8. Use confidence/ambiguity rather than forcing uncertain labels.

## Suggested experiments
- Rule-based baseline for numeric operators and common phrase patterns.
- Span classification (BIO tagging) for expression detection.
- Multi-task classification for expression family + target attribute.
- Slot extraction for operator, value, unit and comparison target.
- Evaluate span precision/recall/F1, label macro-F1, numeric slot exact match and constraint parsing accuracy.
- Split by templates or expression families to reduce template leakage.

## Limitations
English only; constructed examples; uneven domain coverage; provisional labels; not representative of real customer traffic.
