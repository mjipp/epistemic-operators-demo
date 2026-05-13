from epistemic_operators.demo_data import build_demo_state
from epistemic_operators.operators import normalize_claims, run_pipeline, summarize_state


def test_normalize_claims_is_idempotent_for_claims_and_links() -> None:
    once = normalize_claims(build_demo_state())
    twice = normalize_claims(once)

    assert twice.claims == once.claims
    assert twice.links == once.links


def test_full_pipeline_produces_deterministic_output() -> None:
    first = summarize_state(run_pipeline(build_demo_state()))
    second = summarize_state(run_pipeline(build_demo_state()))

    assert first == second
    assert "compound a reduces neuropathic pain behavior" in first
    assert "## Audit Log" in first
