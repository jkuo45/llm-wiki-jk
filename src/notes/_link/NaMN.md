---
title: NaMN
description: Nicotinic acid mononucleotide (NaMN) is the deamidated NAD+ precursor produced by QPRT from quinolinic acid (kynurenine pathway) and by NAPRT from nicotinic acid (Preiss-Handler pathway), converted by NMNAT to NaAD and then NAD+.
protected: false
created: 2026-12-09
updated: 2026-12-09
tags:
  - chemical-compound
  - nad-plus
  - metabolite
  - entity
entity_type_1: chemical-compound
aliases:
  - Nicotinic acid mononucleotide
  - Nicotinate mononucleotide
  - NaMN
url: '#'
source: '#'
---

# NaMN

**Nicotinic acid mononucleotide (NaMN)** is a deamidated mononucleotide precursor of [[NAD+]]. It is the shared intermediate of the two de novo NAD+ biosynthetic inputs — the [[Kynurenine Pathway]] (tryptophan) and the [[Preiss-Handler Pathway]] (nicotinic acid) — and is converted by [[NMNAT]] to nicotinic acid adenine dinucleotide (NaAD), which is amidated (NAD synthase) to NAD+.

## Chemical Properties & Classification

- **Class:** mononucleotide; the nicotinic-acid (carboxyl) analogue of [[NMN]] (nicotinamide mononucleotide) — NaMN carries a free carboxylate where NMN carries a carboxamide.
- **Formation:**
  - [[QPRT]]: quinolinic acid (QA) + PRPP → NaMN + CO₂ + PPi (terminal step of the kynurenine pathway).
  - [[NAPRT]]: nicotinic acid (NA) + PRPP → NaMN + PPi (Preiss-Handler pathway, rate-limiting for niacin utilization).
- **Consumption:** [[NMNAT]]: NaMN → NaAD; NaAD → NAD+ by NAD synthase.

## Mechanism & Pathway Flux

NaMN abundance reports flux through the deamidated (Preiss-Handler/kynurenine) routes of NAD+ synthesis, as opposed to the amidated salvage route (nicotinamide → NMN → NAD+). It is used as a measurable readout of increased de novo NAD+ biosynthetic flux when NAD+ itself is hard to quantify in small samples (rapid turnover, low abundance, instability) — e.g. oral [[Nicotinamide Riboside]] raises NaMN in mice and humans, partly via gut-microbiome conversion of NR to deamidated precursors (nicotinic acid, NaMN).

> [!info]
> Source: [[_document_ - NAD+ depletion drives age-related monocyte hyperinflammation after stroke and is reversed by nicotinamide riboside - Journal of Neuroinflammation|Cabrera et al., J Neuroinflammation 2025]]
> In aged mice after distal MCAO stroke, blood monocyte [[Quinolinic Acid]] (QA) accumulates at 24–72 h while NAD+ is depleted, consistent with impaired QA→NaMN conversion (QPRT step) in aged monocytes. Four weeks of oral NR pretreatment (400 mg/kg/day) significantly increased monocyte NaMN and decreased QA in aged (not young) stroked mice, indicating restored de novo flux; gut NA and NAD+ likewise rose in aged NR-treated mice.

## Dual Role of Its Precursor

NaMN sits immediately downstream of QA, so NaMN scarcity and QA accumulation are coupled: when QPRT flux fails, the neurotoxic QA pool rises (NMDA-receptor agonist, inflammatory mediator) at the same time as NAD+ repletion fails. Restoring flux (e.g. by NR-driven precursor supply) lowers QA and raises NaMN simultaneously.

## Documents

- [[_document_ - NAD+ depletion drives age-related monocyte hyperinflammation after stroke and is reversed by nicotinamide riboside - Journal of Neuroinflammation|Cabrera et al., J Neuroinflammation 2025]]
  - Aged post-stroke monocytes: QA accumulates and NaMN conversion is impaired; NR pretreatment increases NaMN and decreases QA.
- [[_document_ - The Sirtuin Network Linking NAD+ Metabolism, Mitochondrial Function, and Metabolic Homoeostasis]]
  - Places NaMN in the Preiss-Handler route downstream of QPRT-mediated QA conversion in the compartmentalised sirtuin/NAD+ network.

## Connections

- [[NAD+]] — downstream product; NaMN is the last shared deamidated intermediate before NaAD/NAD+
- [[QPRT]] — synthesizes NaMN from quinolinic acid + PRPP (kynurenine pathway terminus)
- [[NAPRT]] — synthesizes NaMN from nicotinic acid + PRPP (Preiss-Handler pathway)
- [[Quinolinic Acid]] — immediate upstream substrate; NaMN scarcity couples to QA accumulation/neurotoxicity
- [[Kynurenine Pathway]] — tryptophan route feeding NaMN via QA
- [[Preiss-Handler Pathway]] — nicotinic-acid route feeding NaMN via NAPRT
- [[NMNAT]] — consumes NaMN, converting it to NaAD en route to NAD+
- [[Nicotinamide Riboside]] — oral NR raises NaMN (directly and via microbiome deamidated metabolism), used as a flux readout
- [[Monocytes]] — aged monocyte NaMN/QA balance after stroke reports de novo NAD+ flux failure

## Linking Summary

- New links added: [[NAD+]], [[QPRT]], [[NAPRT]], [[Quinolinic Acid]], [[Kynurenine Pathway]], [[Preiss-Handler Pathway]], [[NMNAT]], [[Nicotinamide Riboside]], [[Monocytes]]
- Strong connections to strengthen: NaMN ↔ [[QPRT]] / [[NAPRT]] (the two synthetic routes); NaMN ↔ [[Quinolinic Acid]] (coupled precursor–product bottleneck)
