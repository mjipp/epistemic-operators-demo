"""Fictional toy data for the epistemic operators demo."""

from __future__ import annotations

from epistemic_operators.models import Claim, EvidenceItem, EvidenceType, KnowledgeState, Provenance, Relation


def build_demo_state() -> KnowledgeState:
    """Return a small fictional biomedical knowledge state."""

    lab_note = Provenance(
        source_id="toy-lab-note",
        title="Fictional internal synthesis note for Compound A",
        year=2026,
        note="Created for this public demo; not real biomedical data.",
    )

    claims = (
        Claim(
            id="C1",
            text="Compound A reduces neuropathic pain behavior in a rodent model.",
            provenance=(lab_note,),
            assumptions=("Rodent behavior is only a proxy for human pain.",),
        ),
        Claim(
            id="C2",
            text="Compound A reduces neuropathic pain behaviors in rodents",
            provenance=(lab_note,),
        ),
        Claim(
            id="C3",
            text="Compound A acts through receptor X.",
            provenance=(lab_note,),
            assumptions=("Receptor binding is not the same as causal mechanism.",),
        ),
        Claim(
            id="C4",
            text="Compound A is ready for clinical use.",
            provenance=(lab_note,),
        ),
    )

    evidence = (
        EvidenceItem(
            id="E1",
            text="A fictional blinded preclinical behavioral study reports lower neuropathic pain behavior after Compound A in a rodent model.",
            evidence_type=EvidenceType.PRECLINICAL_BEHAVIORAL,
            strength=0.82,
            provenance=Provenance("study-001", "Toy rodent behavior study", 2025),
            keywords=("compound a", "neuropathic pain behavior", "rodent model"),
            relation_hint=Relation.SUPPORTS,
        ),
        EvidenceItem(
            id="E2",
            text="A fictional in vitro receptor assay finds Compound A binds receptor X with moderate selectivity.",
            evidence_type=EvidenceType.IN_VITRO_ASSAY,
            strength=0.68,
            provenance=Provenance("assay-002", "Toy receptor X binding assay", 2024),
            keywords=("compound a", "receptor x", "mechanism"),
            relation_hint=Relation.SUPPORTS,
        ),
        EvidenceItem(
            id="E3",
            text="A fictional review article says rodent analgesic results often fail to translate to clinical use.",
            evidence_type=EvidenceType.REVIEW,
            strength=0.58,
            provenance=Provenance("review-003", "Toy review on translational uncertainty", 2023),
            keywords=("rodent", "clinical use", "translation", "pain behavior"),
            relation_hint=Relation.CONTEXT,
        ),
        EvidenceItem(
            id="E4",
            text="A fictional anecdotal report claims one animal looked calmer after Compound A.",
            evidence_type=EvidenceType.ANECDOTAL,
            strength=0.25,
            provenance=Provenance("note-004", "Toy anecdotal observation", 2026),
            keywords=("compound a", "pain behavior", "anecdotal"),
            relation_hint=Relation.SUPPORTS,
        ),
        EvidenceItem(
            id="E5",
            text="A fictional contradictory replication finds Compound A did not reduce neuropathic pain behavior in a rodent model.",
            evidence_type=EvidenceType.PRECLINICAL_BEHAVIORAL,
            strength=0.74,
            provenance=Provenance("study-005", "Toy negative replication", 2026),
            keywords=("compound a", "neuropathic pain behavior", "rodent model", "contradictory"),
            relation_hint=Relation.CONTRADICTS,
        ),
    )

    return KnowledgeState(claims=claims, evidence=evidence)
