# Epistemic Operators Demo Output

> Fictional toy biomedical example. Do not treat as scientific or medical evidence.

## Claims

### C1: compound a reduces neuropathic pain behavior in a rodent model

- Confidence: 0.42 (contested)
- Normalized from: Compound A reduces neuropathic pain behavior in a rodent model.; Compound A reduces neuropathic pain behaviors in rodents
- Assumptions: Rodent behavior is only a proxy for human pain.
- Gaps / open questions:
  - Contradictory evidence should be resolved before relying on this claim.
- Evidence links:
  - Context `E3` (review, strength 0.58): A fictional review article says rodent analgesic results often fail to translate to clinical use. Source: Toy review on translational uncertainty (2023). Rationale: keyword overlap: behavior, pain, reduces, rodent.
  - Contradicts `E5` (preclinical_behavioral, strength 0.74): A fictional contradictory replication finds Compound A did not reduce neuropathic pain behavior in a rodent model. Source: Toy negative replication (2026). Rationale: keyword overlap: behavior, model, neuropathic, pain, rodent.
  - Supports `E1` (preclinical_behavioral, strength 0.82): A fictional blinded preclinical behavioral study reports lower neuropathic pain behavior after Compound A in a rodent model. Source: Toy rodent behavior study (2025). Rationale: keyword overlap: behavior, model, neuropathic, pain, rodent.
  - Supports `E4` (anecdotal, strength 0.25): A fictional anecdotal report claims one animal looked calmer after Compound A. Source: Toy anecdotal observation (2026). Rationale: keyword overlap: behavior, pain.

### C3: compound a acts through receptor x

- Confidence: 0.48 (low)
- Normalized from: Compound A acts through receptor X.
- Assumptions: Receptor binding is not the same as causal mechanism.
- Gaps / open questions:
  - Supporting evidence is weak or indirect.
- Evidence links:
  - Supports `E2` (in_vitro_assay, strength 0.68): A fictional in vitro receptor assay finds Compound A binds receptor X with moderate selectivity. Source: Toy receptor X binding assay (2024). Rationale: keyword overlap: receptor, x.

### C4: compound a is ready for clinical use

- Confidence: 0.29 (weak / under-specified)
- Normalized from: Compound A is ready for clinical use.
- Gaps / open questions:
  - No direct supporting evidence.
  - No fictional clinical trial evidence is present.
- Evidence links:
  - Context `E3` (review, strength 0.58): A fictional review article says rodent analgesic results often fail to translate to clinical use. Source: Toy review on translational uncertainty (2023). Rationale: keyword overlap: clinical, use.

## Audit Log

- normalize_claims: canonicalized and deduplicated claims
- attach_evidence: linked evidence using keyword overlap
- identify_gaps: annotated missing, weak, and contradictory support
- refine_confidence: recalculated confidence from evidence links
