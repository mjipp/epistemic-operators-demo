"""Markdown report generation for knowledge states."""

from __future__ import annotations

from collections import defaultdict

from epistemic_operators.models import KnowledgeState, Relation


def render_markdown(state: KnowledgeState) -> str:
    """Render a deterministic markdown summary of the current state."""

    evidence_by_id = {item.id: item for item in state.evidence}
    links_by_claim = defaultdict(list)
    for link in state.links:
        links_by_claim[link.claim_id].append(link)

    lines: list[str] = [
        "# Epistemic Operators Demo Output",
        "",
        "Demonstration output using manually curated summaries derived from published biomedical abstracts. Not a medical recommendation system.",
        "",
        "## Claims",
        "",
    ]

    for claim in sorted(state.claims, key=lambda c: c.id):
        lines.extend(
            [
                f"### {claim.id}: {claim.text}",
                "",
                f"- Confidence: {claim.confidence:.2f} ({claim.uncertainty})",
            ]
        )
        if claim.normalized_from:
            lines.append(f"- Normalized from: {'; '.join(claim.normalized_from)}")
        if claim.assumptions:
            lines.append(f"- Assumptions: {'; '.join(claim.assumptions)}")
        if claim.gaps:
            lines.append("- Gaps / open questions:")
            for gap in claim.gaps:
                lines.append(f"  - {gap}")
        else:
            lines.append("- Gaps / open questions: none flagged by toy operators")

        claim_links = sorted(links_by_claim.get(claim.id, []), key=lambda l: (l.relation, l.evidence_id))
        if claim_links:
            lines.append("- Evidence links:")
            for link in claim_links:
                item = evidence_by_id[link.evidence_id]
                relation = _relation_label(link.relation)
                source = item.provenance
                lines.append(
                    f"  - {relation} `{item.id}` ({item.evidence_type.value}, strength {item.strength:.2f}): "
                    f"{item.text} Source: {source.title} ({source.year}). Rationale: {link.rationale}."
                )
        else:
            lines.append("- Evidence links: none")
        lines.append("")

    lines.extend(["## Audit Log", ""])
    for entry in state.audit_log:
        lines.append(f"- {entry}")

    return "\n".join(lines).rstrip() + "\n"


def _relation_label(relation: Relation) -> str:
    if relation == Relation.SUPPORTS:
        return "Supports"
    if relation == Relation.CONTRADICTS:
        return "Contradicts"
    return "Context"
