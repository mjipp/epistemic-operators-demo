"""Typed data structures for a small scientific knowledge state.

The models intentionally use dataclasses rather than a database or framework.
That keeps every transformation easy to inspect in tests and examples.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from enum import Enum
from typing import Any


class EvidenceType(str, Enum):
    """Coarse evidence categories used by the toy scoring model."""

    RANDOMIZED_CLINICAL_TRIAL = "randomized_clinical_trial"
    SYSTEMATIC_REVIEW = "systematic_review"
    OBSERVATIONAL_HUMAN = "observational_human"
    ANIMAL_PRECLINICAL = "animal_preclinical"
    PRECLINICAL_BEHAVIORAL = "preclinical_behavioral"
    IN_VITRO_ASSAY = "in_vitro_assay"
    REVIEW = "review"
    ANECDOTAL = "anecdotal"


class Relation(str, Enum):
    """Relationship between a claim and an evidence item."""

    SUPPORTS = "supports"
    CONTRADICTS = "contradicts"
    CONTEXT = "context"


@dataclass(frozen=True)
class Provenance:
    """Source metadata preserved through all operators."""

    source_id: str
    title: str
    year: int
    url: str | None = None
    note: str = ""


@dataclass(frozen=True)
class EvidenceItem:
    """A fictional evidence record that can be linked to claims."""

    id: str
    text: str
    evidence_type: EvidenceType
    strength: float
    provenance: Provenance
    keywords: tuple[str, ...] = ()
    relation_hint: Relation = Relation.SUPPORTS

    def __post_init__(self) -> None:
        if not 0.0 <= self.strength <= 1.0:
            raise ValueError("Evidence strength must be between 0 and 1.")


@dataclass(frozen=True)
class EvidenceLink:
    """Inspectable link between one claim and one evidence item."""

    claim_id: str
    evidence_id: str
    relation: Relation
    score: float
    rationale: str


@dataclass(frozen=True)
class Claim:
    """A scientific claim plus confidence, provenance, and open caveats."""

    id: str
    text: str
    confidence: float = 0.35
    uncertainty: str = "unscored"
    provenance: tuple[Provenance, ...] = ()
    assumptions: tuple[str, ...] = ()
    gaps: tuple[str, ...] = ()
    normalized_from: tuple[str, ...] = ()

    def with_updates(self, **changes: Any) -> "Claim":
        return replace(self, **changes)


@dataclass(frozen=True)
class KnowledgeState:
    """A complete, immutable snapshot of the reasoning state."""

    claims: tuple[Claim, ...] = ()
    evidence: tuple[EvidenceItem, ...] = ()
    links: tuple[EvidenceLink, ...] = ()
    audit_log: tuple[str, ...] = field(default_factory=tuple)

    def with_updates(self, **changes: Any) -> "KnowledgeState":
        return replace(self, **changes)
