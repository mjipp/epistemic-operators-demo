"""Small deterministic scoring utilities for evidence and confidence."""

from __future__ import annotations

from epistemic_operators.models import EvidenceItem, EvidenceType, Relation

TYPE_WEIGHT: dict[EvidenceType, float] = {
    EvidenceType.SYSTEMATIC_REVIEW: 1.00,
    EvidenceType.RANDOMIZED_CLINICAL_TRIAL: 0.95,
    EvidenceType.OBSERVATIONAL_HUMAN: 0.70,
    EvidenceType.ANIMAL_PRECLINICAL: 0.75,
    EvidenceType.PRECLINICAL_BEHAVIORAL: 0.75,
    EvidenceType.IN_VITRO_ASSAY: 0.55,
    EvidenceType.REVIEW: 0.50,
    EvidenceType.ANECDOTAL: 0.20,
}


def evidence_weight(item: EvidenceItem) -> float:
    """Return a bounded weight from the evidence type and stated strength."""

    return round(TYPE_WEIGHT[item.evidence_type] * item.strength, 3)


def confidence_from_links(linked_items: list[tuple[EvidenceItem, Relation]]) -> float:
    """Compute confidence from linked evidence, including contradictions.

    This is deliberately simple: support and contradiction are accumulated
    separately, then converted into a bounded confidence. It is not a claim
    about real biomedical inference; it is a transparent operator demo.
    """

    if not linked_items:
        return 0.2

    support = sum(evidence_weight(item) for item, rel in linked_items if rel == Relation.SUPPORTS)
    contradiction = sum(
        evidence_weight(item) for item, rel in linked_items if rel == Relation.CONTRADICTS
    )
    context = sum(evidence_weight(item) * 0.25 for item, rel in linked_items if rel == Relation.CONTEXT)

    raw = 0.25 + (0.45 * min(support + context, 1.5)) - (0.35 * min(contradiction, 1.5))
    return round(max(0.05, min(raw, 0.95)), 2)


def uncertainty_label(confidence: float, has_contradiction: bool, has_gap: bool) -> str:
    """Map numeric confidence to a compact qualitative label."""

    if has_contradiction:
        return "contested"
    if has_gap and confidence < 0.45:
        return "weak / under-specified"
    if confidence >= 0.75:
        return "relatively strong for toy data"
    if confidence >= 0.5:
        return "moderate"
    return "low"
