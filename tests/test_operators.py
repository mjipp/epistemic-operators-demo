from epistemic_operators.demo_data import build_demo_state
from epistemic_operators.models import Relation
from epistemic_operators.operators import (
    attach_evidence,
    identify_gaps,
    normalize_claims,
    refine_confidence,
)


def test_duplicate_claim_normalization() -> None:
    state = normalize_claims(build_demo_state())

    assert len(state.claims) == 3
    pain_claim = next(claim for claim in state.claims if claim.id == "C1")
    assert pain_claim.text == "compound a reduces neuropathic pain behavior in a rodent model"
    assert len(pain_claim.normalized_from) == 2


def test_evidence_attachment() -> None:
    state = attach_evidence(normalize_claims(build_demo_state()))

    pain_links = {link.evidence_id: link for link in state.links if link.claim_id == "C1"}
    assert {"E1", "E5"}.issubset(pain_links)
    assert pain_links["E1"].relation == Relation.SUPPORTS
    assert pain_links["E5"].relation == Relation.CONTRADICTS


def test_weak_evidence_gap_detection() -> None:
    state = normalize_claims(build_demo_state())
    state = attach_evidence(state)
    state = identify_gaps(state)

    clinical_claim = next(claim for claim in state.claims if claim.id == "C4")
    assert "No direct supporting evidence." in clinical_claim.gaps
    assert "No fictional clinical trial evidence is present." in clinical_claim.gaps


def test_confidence_scoring() -> None:
    state = normalize_claims(build_demo_state())
    state = attach_evidence(state)
    state = identify_gaps(state)
    state = refine_confidence(state)

    pain_claim = next(claim for claim in state.claims if claim.id == "C1")
    mechanism_claim = next(claim for claim in state.claims if claim.id == "C3")
    clinical_claim = next(claim for claim in state.claims if claim.id == "C4")

    assert pain_claim.uncertainty == "contested"
    assert mechanism_claim.confidence > clinical_claim.confidence
    assert clinical_claim.confidence < 0.5
