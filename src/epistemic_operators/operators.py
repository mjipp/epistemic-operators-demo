"""Epistemic operators over immutable knowledge-state snapshots."""

from __future__ import annotations

import re
from collections import defaultdict

from epistemic_operators.models import Claim, EvidenceItem, EvidenceLink, KnowledgeState, Relation
from epistemic_operators.report import render_markdown
from epistemic_operators.scoring import confidence_from_links, uncertainty_label


STOPWORDS = {
    "a",
    "an",
    "and",
    "compound",
    "for",
    "in",
    "is",
    "of",
    "the",
    "through",
    "to",
}

SYNONYMS = {
    "analgesic": "reduces pain",
    "pain-like": "pain behavior",
    "receptor-x": "receptor x",
    "rodents": "rodent",
}


def canonicalize_text(text: str) -> str:
    """Normalize wording enough to make duplicate toy claims collapse."""

    normalized = text.strip().lower()
    normalized = normalized.replace("ready for human clinical use", "ready for clinical use")
    normalized = normalized.replace("neuropathic pain behaviors", "neuropathic pain behavior")
    for before, after in SYNONYMS.items():
        normalized = normalized.replace(before, after)
    normalized = re.sub(r"[^a-z0-9\s\-]", "", normalized)
    normalized = re.sub(r"\s+", " ", normalized).strip()
    normalized = re.sub(r"\bin rodent$", "in a rodent model", normalized)
    return normalized


def claim_terms(text: str) -> set[str]:
    """Extract simple lexical terms for deterministic matching."""

    return {term for term in canonicalize_text(text).split() if term not in STOPWORDS}


def normalize_claims(state: KnowledgeState) -> KnowledgeState:
    """Standardize claim wording and merge duplicate claims.

    When duplicates are merged, the output claim keeps the first claim id and
    accumulates provenance plus original wordings in ``normalized_from``.
    """

    by_canonical: dict[str, Claim] = {}
    order: list[str] = []

    for claim in state.claims:
        canonical = canonicalize_text(claim.text)
        original_wordings = (claim.text,) if claim.text != canonical else ()
        normalized_from = tuple(dict.fromkeys((*claim.normalized_from, *original_wordings)))
        updated = claim.with_updates(text=canonical, normalized_from=normalized_from)

        if canonical not in by_canonical:
            by_canonical[canonical] = updated
            order.append(canonical)
            continue

        existing = by_canonical[canonical]
        by_canonical[canonical] = existing.with_updates(
            confidence=max(existing.confidence, updated.confidence),
            provenance=tuple(dict.fromkeys((*existing.provenance, *updated.provenance))),
            assumptions=tuple(dict.fromkeys((*existing.assumptions, *updated.assumptions))),
            gaps=tuple(dict.fromkeys((*existing.gaps, *updated.gaps))),
            normalized_from=tuple(
                dict.fromkeys((*existing.normalized_from, *updated.normalized_from))
            ),
        )

    id_map = {
        claim.id: by_canonical[canonicalize_text(claim.text)].id
        for claim in state.claims
        if by_canonical[canonicalize_text(claim.text)].id != claim.id
    }
    links = tuple(
        EvidenceLink(
            claim_id=id_map.get(link.claim_id, link.claim_id),
            evidence_id=link.evidence_id,
            relation=link.relation,
            score=link.score,
            rationale=link.rationale,
        )
        for link in state.links
    )
    deduped_links = tuple({(l.claim_id, l.evidence_id, l.relation): l for l in links}.values())

    return state.with_updates(
        claims=tuple(by_canonical[key] for key in order),
        links=deduped_links,
        audit_log=(*state.audit_log, "normalize_claims: canonicalized and deduplicated claims"),
    )


def attach_evidence(state: KnowledgeState, threshold: float = 0.24) -> KnowledgeState:
    """Link evidence to claims with a transparent keyword overlap heuristic."""

    existing = {(link.claim_id, link.evidence_id, link.relation): link for link in state.links}

    for claim in state.claims:
        terms = claim_terms(claim.text)
        for item in state.evidence:
            evidence_terms = claim_terms(" ".join((item.text, " ".join(item.keywords))))
            if not terms:
                continue
            overlap = terms & evidence_terms
            score = round(len(overlap) / len(terms), 2)
            if score >= threshold:
                relation = item.relation_hint
                rationale = f"keyword overlap: {', '.join(sorted(overlap))}"
                existing[(claim.id, item.id, relation)] = EvidenceLink(
                    claim_id=claim.id,
                    evidence_id=item.id,
                    relation=relation,
                    score=score,
                    rationale=rationale,
                )

    return state.with_updates(
        links=tuple(sorted(existing.values(), key=lambda l: (l.claim_id, l.evidence_id, l.relation))),
        audit_log=(*state.audit_log, "attach_evidence: linked evidence using keyword overlap"),
    )


def identify_gaps(state: KnowledgeState) -> KnowledgeState:
    """Flag claims with missing, weak, or contradictory evidence."""

    links_by_claim: dict[str, list[EvidenceLink]] = defaultdict(list)
    evidence_by_id = {item.id: item for item in state.evidence}
    for link in state.links:
        links_by_claim[link.claim_id].append(link)

    updated_claims: list[Claim] = []
    for claim in state.claims:
        links = links_by_claim.get(claim.id, [])
        support_links = [link for link in links if link.relation == Relation.SUPPORTS]
        contradiction_links = [link for link in links if link.relation == Relation.CONTRADICTS]
        support_strength = sum(evidence_by_id[link.evidence_id].strength for link in support_links)

        gaps: list[str] = []
        if not links:
            gaps.append("No directly attached evidence.")
        if not support_links:
            gaps.append("No direct supporting evidence.")
        if support_links and support_strength < 0.75:
            gaps.append("Supporting evidence is weak or indirect.")
        if contradiction_links:
            gaps.append("Contradictory evidence should be resolved before relying on this claim.")
        if "clinical use" in claim.text and not any(
            "clinical trial" in evidence_by_id[link.evidence_id].text.lower() for link in links
        ):
            gaps.append("No fictional clinical trial evidence is present.")

        updated_claims.append(claim.with_updates(gaps=tuple(dict.fromkeys(gaps))))

    return state.with_updates(
        claims=tuple(updated_claims),
        audit_log=(*state.audit_log, "identify_gaps: annotated missing, weak, and contradictory support"),
    )


def refine_confidence(state: KnowledgeState) -> KnowledgeState:
    """Update confidence and uncertainty labels from linked evidence."""

    evidence_by_id = {item.id: item for item in state.evidence}
    links_by_claim: dict[str, list[EvidenceLink]] = defaultdict(list)
    for link in state.links:
        links_by_claim[link.claim_id].append(link)

    updated_claims: list[Claim] = []
    for claim in state.claims:
        links = links_by_claim.get(claim.id, [])
        linked_items: list[tuple[EvidenceItem, Relation]] = [
            (evidence_by_id[link.evidence_id], link.relation) for link in links
        ]
        confidence = confidence_from_links(linked_items)
        has_contradiction = any(link.relation == Relation.CONTRADICTS for link in links)
        label = uncertainty_label(confidence, has_contradiction, bool(claim.gaps))
        updated_claims.append(claim.with_updates(confidence=confidence, uncertainty=label))

    return state.with_updates(
        claims=tuple(updated_claims),
        audit_log=(*state.audit_log, "refine_confidence: recalculated confidence from evidence links"),
    )


def summarize_state(state: KnowledgeState) -> str:
    """Render an inspectable markdown report."""

    return render_markdown(state)


def run_pipeline(state: KnowledgeState) -> KnowledgeState:
    """Run the complete deterministic operator sequence."""

    current = normalize_claims(state)
    current = attach_evidence(current)
    current = identify_gaps(current)
    current = refine_confidence(current)
    return current
