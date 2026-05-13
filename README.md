# epistemic-operators-demo

A small, self-contained Python project demonstrating transparent, iterative scientific reasoning over constrained knowledge states.

This repository is intentionally compact. It does not use proprietary code, private data, or external APIs. It includes both a fictional toy example and a manually curated abstract-derived 
demonstration using published biomedical literature summaries. The project is intended to show a programming style for provenance-aware reasoning systems, not to make biomedical or medical 
recommendations.

## What This Project Demonstrates

The project models a lightweight scientific knowledge state containing:

- claims
- evidence items
- links between claims and evidence
- confidence and uncertainty annotations
- provenance metadata
- assumptions, gaps, and audit history

It then applies deterministic “epistemic operators” that transform one knowledge-state snapshot into the next. Each operator is designed to be readable, typed, mostly pure, and inspectable in tests.

## Why Provenance And Stability Matter

Long-horizon reasoning systems need to preserve where each belief came from, why it changed, and whether repeated reasoning steps keep changing the state. Without provenance, a system cannot explain its conclusions. Without stable operators, iterative reasoning can drift, duplicate, or amplify artifacts of the reasoning process itself.

This demo treats the knowledge state as an immutable snapshot. Operators return updated snapshots and append audit-log entries. That makes it easy to compare states, test idempotence, and inspect how evidence affected confidence.

## Operators

- `normalize_claims`: canonicalizes wording and merges duplicate claims while preserving original wording and provenance.
- `attach_evidence`: links evidence to claims using deterministic keyword overlap.
- `identify_gaps`: flags missing, weak, indirect, or contradictory evidence.
- `refine_confidence`: updates confidence scores from evidence strength, evidence type, and contradiction flags.
- `summarize_state`: renders a transparent markdown summary of claims, evidence, uncertainty, gaps, and the audit log.

## How To Run The Demo

```bash
PYTHONPATH=src python3 -m epistemic_operators.cli
```

To write the report to a file:

```bash
PYTHONPATH=src python3 -m epistemic_operators.cli --output examples/example_output.md
```

If you install the project locally, the console script is also available:

```bash
pip install -e .
epistemic-demo
```

## How To Run Tests

```bash
pip install -e ".[dev]"
pytest
```

The tests cover duplicate claim normalization, evidence attachment, gap detection, confidence scoring, normalization idempotence, and deterministic pipeline output.

## Toy Data

The fictional biomedical example includes claims such as:

- “Compound A reduces neuropathic pain behavior in a rodent model.”
- “Compound A acts through receptor X.”
- “Compound A is ready for clinical use.”

The evidence includes a fictional preclinical behavioral study, in vitro receptor assay, review article, anecdotal report, and contradictory replication. None of these sources are real.

## Limitations And Next Steps

This is a prototype, not a scientific inference engine. The matching heuristic is lexical, the confidence model is hand-built, and the evidence ontology is deliberately tiny.

Natural next steps would include richer provenance graphs, calibrated uncertainty models, structured contradiction handling, clearer separation between evidence relevance and evidence strength, and comparison views that show exactly what changed between two knowledge-state snapshots.
