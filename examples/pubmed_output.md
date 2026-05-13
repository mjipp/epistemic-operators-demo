# Epistemic Operators Demo Output

Demonstration output using manually curated summaries derived from published biomedical abstracts. Not a medical recommendation system.

## Claims

### C1: cbd or cbd-like cannabinoids reduce chemotherapy-induced peripheral neuropathy in preclinical models

- Confidence: 0.28 (contested)
- Normalized from: CBD or CBD-like cannabinoids reduce chemotherapy-induced peripheral neuropathy in preclinical models.
- Assumptions: Rodent allodynia and hyperalgesia are imperfect proxies for human CIPN.
- Gaps / open questions:
  - Contradictory evidence should be resolved before relying on this claim.
- Evidence links:
  - Contradicts `E5` (randomized_clinical_trial, strength 0.76): A pilot randomized placebo-controlled study of oral cannabis capsules containing CBD and THC reported feasibility and tolerability but no efficacy signal, with several endpoints worse than placebo. Source: Oral Cannabis for Taxane-Induced Neuropathy: A Pilot Randomized Placebo-Controlled Study (2025). Rationale: keyword overlap: cbd, neuropathy, peripheral.
  - Supports `E1` (animal_preclinical, strength 0.84): A rat CIPN study reported that CBD prevented development of mechanical and thermal sensitivity after paclitaxel, with durable effects up to seven weeks. Source: Prevention of Allodynia and Hyperalgesia by Cannabidiol in a Rat Model of Chemotherapy-Induced Peripheral Neuropathy (2025). Rationale: keyword overlap: cbd, chemotherapy-induced, neuropathy, peripheral, preclinical.

### C2: cbd is clinically established for chemotherapy-induced peripheral neuropathy

- Confidence: 0.26 (contested)
- Normalized from: CBD is clinically established for chemotherapy-induced peripheral neuropathy.
- Gaps / open questions:
  - Contradictory evidence should be resolved before relying on this claim.
- Evidence links:
  - Contradicts `E4` (randomized_clinical_trial, strength 0.78): A pilot randomized placebo-controlled trial of topical CBD cream for established CIPN found similar CIPN scores with CBD and placebo and did not support efficacy for the studied product. Source: Topical Cannabidiol for Established Chemotherapy-Induced Neuropathy: A Pilot Randomized Placebo-Controlled Trial (2024). Rationale: keyword overlap: cbd, established.
  - Contradicts `E5` (randomized_clinical_trial, strength 0.76): A pilot randomized placebo-controlled study of oral cannabis capsules containing CBD and THC reported feasibility and tolerability but no efficacy signal, with several endpoints worse than placebo. Source: Oral Cannabis for Taxane-Induced Neuropathy: A Pilot Randomized Placebo-Controlled Study (2025). Rationale: keyword overlap: cbd, neuropathy, peripheral.
  - Supports `E1` (animal_preclinical, strength 0.84): A rat CIPN study reported that CBD prevented development of mechanical and thermal sensitivity after paclitaxel, with durable effects up to seven weeks. Source: Prevention of Allodynia and Hyperalgesia by Cannabidiol in a Rat Model of Chemotherapy-Induced Peripheral Neuropathy (2025). Rationale: keyword overlap: cbd, chemotherapy-induced, neuropathy, peripheral.
  - Supports `E9` (animal_preclinical, strength 0.70): A diabetic neuropathy study reported that CBD combined with beta-caryophyllene reduced pain hypersensitivity and modulated mitochondrial quality control, oxidative stress, inflammatory, AMPK/sirT3/Nrf2, and NLRP3/NFkB pathways. Source: Cannabidiol and Beta-Caryophyllene Combination Attenuates Diabetic Neuropathy by Inhibiting NLRP3 Inflammasome/NFκB through the AMPK/sirT3/Nrf2 Axis (2024). Rationale: keyword overlap: cbd, neuropathy.

### C3: cannabinoid-based medicines show mixed clinical evidence for neuropathic pain

- Confidence: 0.38 (weak / under-specified)
- Normalized from: Cannabinoid-based medicines show mixed clinical evidence for neuropathic pain.
- Gaps / open questions:
  - No direct supporting evidence.
- Evidence links:
  - Context `E10` (review, strength 0.66): A review of cannabidiol and pain described animal studies suggesting analgesic effects through endocannabinoid, inflammatory, and nociceptive systems, while noting that clinical use remains contentious and requires further investigation. Source: Cannabidiol and pain (2024). Rationale: keyword overlap: clinical, pain.
  - Context `E8` (systematic_review, strength 0.82): A systematic review of cannabis-based medicines for neuropathic pain found that some RCTs reported pain reductions, while others showed no significant benefit; interpretation was limited by small samples, short duration, placebo response, and unblinding. Source: Are Cannabis-Based Medicines a Useful Treatment for Neuropathic Pain? A Systematic Review (2025). Rationale: keyword overlap: evidence, medicines, mixed, neuropathic, pain.

### C4: cbd and related cannabinoids may act through multiple mechanisms including inflammatory oxidative and receptor-mediated pathways

- Confidence: 0.49 (low)
- Normalized from: CBD and related cannabinoids may act through multiple mechanisms including inflammatory oxidative and receptor-mediated pathways.
- Gaps / open questions:
  - Supporting evidence is weak or indirect.
- Evidence links:
  - Supports `E9` (animal_preclinical, strength 0.70): A diabetic neuropathy study reported that CBD combined with beta-caryophyllene reduced pain hypersensitivity and modulated mitochondrial quality control, oxidative stress, inflammatory, AMPK/sirT3/Nrf2, and NLRP3/NFkB pathways. Source: Cannabidiol and Beta-Caryophyllene Combination Attenuates Diabetic Neuropathy by Inhibiting NLRP3 Inflammasome/NFκB through the AMPK/sirT3/Nrf2 Axis (2024). Rationale: keyword overlap: cbd, inflammatory, oxidative, pathways.

## Audit Log

- normalize_claims: canonicalized and deduplicated claims
- attach_evidence: linked evidence using keyword overlap
- identify_gaps: annotated missing, weak, and contradictory support
- refine_confidence: recalculated confidence from evidence links
