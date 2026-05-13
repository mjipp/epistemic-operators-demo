from epistemic_operators.models import (
    Claim,
    EvidenceItem,
    EvidenceType,
    KnowledgeState,
    Provenance,
    Relation,
)


def build_pubmed_test_state() -> KnowledgeState:
    """Real-abstract-derived test state for CBD/cannabinoids and CIPN.

    Evidence summaries are derived from PubMed abstracts supplied for testing.
    This is not a formal systematic review or medical recommendation.
    """

    claims = (
        Claim(
            id="C1",
            text="CBD or CBD-like cannabinoids reduce chemotherapy-induced peripheral neuropathy in preclinical models.",
            assumptions=("Rodent allodynia and hyperalgesia are imperfect proxies for human CIPN.",),
        ),
        Claim(
            id="C2",
            text="CBD is clinically established for chemotherapy-induced peripheral neuropathy.",
        ),
        Claim(
            id="C3",
            text="Cannabinoid-based medicines show mixed clinical evidence for neuropathic pain.",
        ),
        Claim(
            id="C4",
            text="CBD and related cannabinoids may act through multiple mechanisms including inflammatory oxidative and receptor-mediated pathways.",
        ),
    )

    evidence = (
        EvidenceItem(
            id="E1",
            text=(
                "A rat CIPN study reported that CBD prevented development of mechanical "
                "and thermal sensitivity after paclitaxel, with durable effects up to seven weeks."
            ),
            evidence_type=EvidenceType.ANIMAL_PRECLINICAL,
            strength=0.84,
            provenance=Provenance(
                source_id="PMID:40622941",
                title="Prevention of Allodynia and Hyperalgesia by Cannabidiol in a Rat Model of Chemotherapy-Induced Peripheral Neuropathy",
                year=2025,
                url="https://pubmed.ncbi.nlm.nih.gov/40622941/",
            ),
            keywords=("cbd", "chemotherapy-induced peripheral neuropathy", "cipn", "rat", "paclitaxel", "allodynia", "hyperalgesia", "preclinical"),
            relation_hint=Relation.SUPPORTS,
        ),
        EvidenceItem(
            id="E2",
            text=(
                "A CBD structural analogue and GPR55 antagonist, KLS-13019, reversed and "
                "prevented paclitaxel- and oxaliplatin-associated allodynia in rats."
            ),
            evidence_type=EvidenceType.ANIMAL_PRECLINICAL,
            strength=0.86,
            provenance=Provenance(
                source_id="PMID:39134424",
                title="KLS-13019, a Novel Structural Analogue of Cannabidiol and GPR55 Receptor Antagonist, Prevents and Reverses Chemotherapy-Induced Peripheral Neuropathy in Rats",
                year=2024,
                url="https://pubmed.ncbi.nlm.nih.gov/39134424/",
            ),
            keywords=("kls-13019", "cbd analogue", "gpr55", "cipn", "paclitaxel", "oxaliplatin", "rat", "allodynia", "preclinical"),
            relation_hint=Relation.SUPPORTS,
        ),
        EvidenceItem(
            id="E3",
            text=(
                "A mouse study found that PECS-101, a CBD fluorinated analogue, prevented "
                "paclitaxel-induced mechanical and cold allodynia through a PPARgamma-dependent mechanism."
            ),
            evidence_type=EvidenceType.ANIMAL_PRECLINICAL,
            strength=0.80,
            provenance=Provenance(
                source_id="PMID:34904193",
                title="The Cannabidiol Analog PECS-101 Prevents Chemotherapy-Induced Neuropathic Pain via PPARγ Receptors",
                year=2022,
                url="https://pubmed.ncbi.nlm.nih.gov/34904193/",
            ),
            keywords=("pecs-101", "cbd analogue", "paclitaxel", "cipn", "mechanical allodynia", "cold allodynia", "ppargamma", "preclinical"),
            relation_hint=Relation.SUPPORTS,
        ),
        EvidenceItem(
            id="E4",
            text=(
                "A pilot randomized placebo-controlled trial of topical CBD cream for established CIPN "
                "found similar CIPN scores with CBD and placebo and did not support efficacy for the studied product."
            ),
            evidence_type=EvidenceType.RANDOMIZED_CLINICAL_TRIAL,  
            strength=0.78,
            provenance=Provenance(
                source_id="PMID:39016024",
                title="Topical Cannabidiol for Established Chemotherapy-Induced Neuropathy: A Pilot Randomized Placebo-Controlled Trial",
                year=2024,
                url="https://pubmed.ncbi.nlm.nih.gov/39016024/",
            ),
            keywords=("cbd", "topical cbd", "cipn", "randomized", "placebo", "clinical trial", "no improvement"),
            relation_hint=Relation.CONTRADICTS,
        ),
        EvidenceItem(
            id="E5",
            text=(
                "A pilot randomized placebo-controlled study of oral cannabis capsules containing CBD and THC "
                "reported feasibility and tolerability but no efficacy signal, with several endpoints worse than placebo."
            ),
            evidence_type=EvidenceType.RANDOMIZED_CLINICAL_TRIAL,  
            strength=0.76,
            provenance=Provenance(
                source_id="PMID:40611810",
                title="Oral Cannabis for Taxane-Induced Neuropathy: A Pilot Randomized Placebo-Controlled Study",
                year=2025,
                url="https://pubmed.ncbi.nlm.nih.gov/40611810/",
            ),
            keywords=("cbd", "thc", "taxane-induced peripheral neuropathy", "tipn", "randomized", "placebo", "clinical trial", "no efficacy"),
            relation_hint=Relation.CONTRADICTS,
        ),
        EvidenceItem(
            id="E6",
            text=(
                "An open-label study in cancer survivors with CIPN reported positive effect sizes after CBD alone "
                "and after CBD combined with multimodal exercise, but concluded that randomized studies are needed."
            ),
            evidence_type=EvidenceType.OBSERVATIONAL_HUMAN,
            strength=0.52,
            provenance=Provenance(
                source_id="PMID:40464985",
                title="Cannabidiol and multi-modal exercise for chemotherapy-induced peripheral neuropathy in cancer survivors",
                year=2025,
                url="https://pubmed.ncbi.nlm.nih.gov/40464985/",
            ),
            keywords=("cbd", "cipn", "cancer survivors", "open-label", "exercise", "observational", "randomized studies needed"),
            relation_hint=Relation.CONTEXT,
        ),
        EvidenceItem(
            id="E7",
            text=(
                "A systematic review of randomized trials found only three completed double-blind RCTs in CIPN, "
                "no improvement versus placebo, and insufficient evidence to support routine use of cannabis-based products."
            ),
            evidence_type=EvidenceType.SYSTEMATIC_REVIEW,
            strength=0.90,
            provenance=Provenance(
                source_id="PMID:42085369",
                title="Cannabinoids in the Treatment of Chemotherapy-Induced Peripheral Neuropathy: A Systematic Review of Randomized Controlled Trials",
                year=2026,
                url="https://pubmed.ncbi.nlm.nih.gov/42085369/",
            ),
            keywords=("cannabinoids", "cipn", "systematic review", "randomized controlled trials", "insufficient evidence", "placebo"),
            relation_hint=Relation.CONTRADICTS,
        ),
        EvidenceItem(
            id="E8",
            text=(
                "A systematic review of cannabis-based medicines for neuropathic pain found that some RCTs reported pain reductions, "
                "while others showed no significant benefit; interpretation was limited by small samples, short duration, placebo response, and unblinding."
            ),
            evidence_type=EvidenceType.SYSTEMATIC_REVIEW,
            strength=0.82,
            provenance=Provenance(
                source_id="PMID:40563456",
                title="Are Cannabis-Based Medicines a Useful Treatment for Neuropathic Pain? A Systematic Review",
                year=2025,
                url="https://pubmed.ncbi.nlm.nih.gov/40563456/",
            ),
            keywords=("cannabis-based medicines", "neuropathic pain", "systematic review", "mixed evidence", "placebo", "small samples"),
            relation_hint=Relation.CONTEXT,
        ),
        EvidenceItem(
            id="E9",
            text=(
                "A diabetic neuropathy study reported that CBD combined with beta-caryophyllene reduced pain hypersensitivity "
                "and modulated mitochondrial quality control, oxidative stress, inflammatory, AMPK/sirT3/Nrf2, and NLRP3/NFkB pathways."
            ),
            evidence_type=EvidenceType.ANIMAL_PRECLINICAL,
            strength=0.70,
            provenance=Provenance(
                source_id="PMID:39062016",
                title="Cannabidiol and Beta-Caryophyllene Combination Attenuates Diabetic Neuropathy by Inhibiting NLRP3 Inflammasome/NFκB through the AMPK/sirT3/Nrf2 Axis",
                year=2024,
                url="https://pubmed.ncbi.nlm.nih.gov/39062016/",
            ),
            keywords=("cbd", "beta-caryophyllene", "diabetic neuropathy", "oxidative stress", "inflammation", "nrf2", "nlrp3", "nfkb", "mechanism"),
            relation_hint=Relation.SUPPORTS,
        ),
        EvidenceItem(
            id="E10",
            text=(
                "A review of cannabidiol and pain described animal studies suggesting analgesic effects through endocannabinoid, "
                "inflammatory, and nociceptive systems, while noting that clinical use remains contentious and requires further investigation."
            ),
            evidence_type=EvidenceType.REVIEW,
            strength=0.66,
            provenance=Provenance(
                source_id="PMID:39029988",
                title="Cannabidiol and pain",
                year=2024,
                url="https://pubmed.ncbi.nlm.nih.gov/39029988/",
            ),
            keywords=("cbd", "pain", "review", "endocannabinoid", "inflammatory", "nociceptive", "animal studies", "contentious"),
            relation_hint=Relation.CONTEXT,
        ),
    )

    return KnowledgeState(claims=claims, evidence=evidence)
