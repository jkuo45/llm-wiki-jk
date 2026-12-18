---
title: MLKL
description: Mixed lineage kinase domain-like protein (MLKL) — the pseudokinase executor of necroptosis; phosphorylated by RIPK3, it oligomerizes at the plasma membrane to rupture the cell, and doubles as a trigger of NLRP3 inflammasome activation.
protected: true
created: 2026-08-29
updated: 2026-12-14
tags:
  - protein
  - cell-death
  - necroptosis
  - inflammation
url: #
source: #
aliases:
  - Mixed lineage kinase domain-like protein
  - Mixed Lineage Kinase Domain-Like
---

# MLKL

**MLKL** (mixed lineage kinase domain-like protein) is the terminal executor of [[Necroptosis]]. It is a pseudokinase — it binds but does not hydrolyze ATP — whose job is not signaling but membrane disruption. When [[Caspase-8]] is inhibited or absent, [[RIPK1]] recruits and activates [[RIPK3]], which phosphorylates MLKL; phosphorylated MLKL oligomerizes and translocates to the plasma membrane, where its four-helix bundle domains form cation channels that rupture the cell and release damage-associated molecular patterns (DAMPs).

## Mechanism of action

- **Activation**: RIPK3 phosphorylates MLKL's activation loop (human Thr357/Ser358), exposing the N-terminal four-helix bundle.
- **Execution**: MLKL oligomers traffic to the plasma membrane (with phosphatidylinositol phosphate binding) and form pores → osmotic swelling, membrane rupture, DAMP release → inflammatory cleanup, or — if uncontrolled — chronic inflammation driving cancer, Alzheimer's, parkinsonism, multiple sclerosis, pulmonary, liver, enteric, and cardiac disease.
- **Inhibitors**: necrosulfonamide (also an indirect [[Gasdermin D|GSDMD]] inhibitor — see below), plus upstream RIPK1 (necrostatin-1) and RIPK3 (GSK872, HS-1371) blockers.

> [!important]
> MLKL is a cell-fate switch, not just an endpoint: its pore-forming K⁺ efflux activates the [[NLRP3]] [[Inflammasome]] (RIPK3/MLKL/NLRP3 axis), linking necroptosis to [[Pyroptosis]]; MLKL intracellular membrane association attenuates [[Autophagy]]; and MLKL-driven membrane-lipid demands make necroptosis and [[Ferroptosis]] mutually alternative via ACSL4-dependent PUFA composition.

> [!info]
> Source: [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]]
> Loss of MLKL completely abolished the QVD-insensitive death triggered by coumermycin-dimerized RIPK3-gyrase in MEFs, while caspase-dependent apoptosis persisted; MLKL is therefore required for RIPK3-induced necroptosis but not for RIPK3-induced apoptosis. The dominant-active mutant Q343A (Gln343→Ala) and the phosphomimetic SSEE mutant (Ser345Glu/Ser347Glu, mimicking RIPK3 phosphorylation at the S345/S347 activation-loop sites) were sufficient to kill WT and *Drp1* −/− MEFs in a QVD-insensitive manner. SSEE killing was potent even without RIPK3 overexpression, placing MLKL downstream of RIPK3 and upstream of any DRP1 requirement. (The original Results sentence reverses the SSEE substitution direction relative to the mutant name.)

> [!info]
> Source: [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]]
> MLKL is regulated beyond RIPK3 phosphorylation: [[BRD4]] transcriptionally promotes MLKL expression, while [[HSP90β]] binds MLKL and protects it from proteasomal degradation to facilitate activation/translocation. During phagocytosis, [[TAM Kinases]] (Tyro3, Axl, Mer) activated by exposed phosphatidylserine can also phosphorylate MLKL, and RIPK1 can phosphorylate MLKL under specific (particularly murine) conditions. The salt-inducible kinase inhibitor HG-9-91-01 suppresses necroptosis by disrupting RIPK3/MLKL interaction. Execution is heterogeneous — a glaucoma axonal-degeneration model shows necroptosis-like death independent of MLKL pore formation, and MLKL can indirectly compromise membranes via ion channels such as TRPM7.

> [!info]
> Source: [[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green, NEJM 2014]]
> In 2014 MLKL was still "a pseudokinase that functions to cause necroptosis in a manner that has not yet been elucidated" — its membrane-pore function had not been defined. Functional evidence available then: [[MLKL]]-deficient mice were protected from cerulein-induced [[Pancreatitis|pancreatitis]] (Wu et al., *Cell Res* 2013), supporting MLKL deletion as the expected confirmation of necroptosis in ischemia-reperfusion injury. [[Necrosulfonamide]] emerged as the first direct inhibitor of human MLKL, establishing MLKL as a druggable target in principle.

## Crosstalk roles (Eskander et al., 2025)

- **Necroptosis → pyroptosis**: MLKL pore formation triggers K⁺ efflux that activates the NLRP3 inflammasome.
- **Necroptosis → autophagy**: activated MLKL translocating to intracellular membranes inhibits autophagic flux.
- **Necroptosis ↔ ferroptosis**: MLKL may deplete membrane PUFA (halting ferroptosis), while [[ACSL4]] overexpression makes membranes refractory to MLKL pores — ACSL4 knockdown inhibits ferroptosis and activates necroptosis (acute kidney failure model).
- **Therapeutic overlap**: necrosulfonamide blocks both MLKL and GSDMD pore formation.

> [!info]
> Source: [[_document_ - FLIP the Switch Regulation of Apoptosis and Necroptosis by cFLIP|Tsuchiya et al. 2015]]
> The review restates the execution arm in sequence: [[RIPK1]] phosphorylates and activates [[RIPK3]], activated RIPK3 phosphorylates MLKL, and phosphorylated MLKL oligomerizes via its N-terminal four-helix bundle, translocates to the plasma membrane and forms pores there. The gate on that cascade is the [[c-FLIP]] isoform balance — FLIP_S heterodimers cannot cleave RIPK1, so the platform persists and RIPK1–RIPK3–MLKL executes necroptosis, whereas FLIP_L heterodimers cleave RIPK1 and prevent it. The functional RIPK1–RIPK3–MLKL axis is therefore required for this death program: cell lines lacking RIPK3 are resistant, and RIPK3 inhibition (chemical or the D161N active-site mutant) blocks necroptosis.

## Documents

- [[_document_ - crosstalk_cell_death_mechanisms_s41420-025-02328-9|Crosstalk Among Cell Death Mechanisms (Eskander et al. 2025)]]
  - MLKL as the necroptosis executor and the crosstalk hub linking necroptosis to pyroptosis (K⁺ efflux → NLRP3), autophagy inhibition, and ferroptosis via membrane-lipid composition.
- [[_document_ - FLIP the Switch Regulation of Apoptosis and Necroptosis by cFLIP|Tsuchiya et al. 2015]]
  - RIPK1→RIPK3→MLKL execution sequence with membrane pore formation; requirement of an intact RIPK1–RIPK3–MLKL axis (RIPK3-negative lines are resistant); c-FLIP isoform balance as the gate that licenses or blocks the axis.
- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026 Front Immunol]]
  - Multilayered MLKL regulation (BRD4 transcription, HSP90 stability, TAM-kinase/RIPK1 phosphorylation) and context-dependent/non-canonical execution (MLKL-pore-independent glaucoma axonopathy; TRPM7-linked membrane compromise).
- [[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green 2014 NEJM — Necroptosis]]
  - MLKL as the (then-unelucidated) pseudokinase executor; MLKL-KO protection in cerulein-induced pancreatitis; necrosulfonamide as the first direct human MLKL inhibitor; MLKL-KO as the awaited confirmation for IRI necroptosis.
- [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]]
  - MLKL is required for RIPK3-dimerization-induced necroptosis (QVD fully rescues *Mlkl* −/− MEFs); dominant-active Q343A and SSEE mutants kill WT and *Drp1* −/− MEFs independently of caspases and of DRP1.

## Connections

- [[RIPK3]] — phosphorylates and activates MLKL; the necrosome's output kinase
- [[RIPK1]] — recruits RIPK3; its kinase activity drives TNF-induced necroptosis
- [[Caspase-8]] — active caspase-8 cleaves RIPK1/RIPK3, preventing MLKL activation; caspase-8 inhibition flips fate to necroptosis
- [[NLRP3]] — MLKL-mediated K⁺ efflux activates the inflammasome, bridging necroptosis to pyroptosis
- [[Pyroptosis]] — the inflammatory lytic death MLKL can secondarily trigger
- [[ACSL4]] — membrane PUFA composition determines MLKL pore susceptibility (necroptosis↔ferroptosis switch)
- [[Autophagy]] — inhibited by MLKL's intracellular membrane association
- [[TNFα]] — the canonical death-ligand stimulus upstream of the TNFR1 necroptosis pathway
- [[Inflammation]] — DAMP release from MLKL-driven rupture fuels inflammatory disease
- [[Sirtuin-Caspase Crosstalk]] — MLKL extends the caspase→regulator network as the non-caspase lytic-death executor
- [[c-FLIP]] — isoform balance gates the axis: FLIP_S licenses RIPK1 persistence, FLIP_L cleaves it
- [[Ripoptosome]] — the platform whose survival when RIPK1 is not cleaved hands off to RIPK3–MLKL
- [[DRP1]] — mitochondrial fission GTPase proposed downstream of MLKL via PGAM5; dispensable for MLKL-driven necroptosis in MEFs
- [[Q-VD-OPh]] — pan-caspase inhibitor that separates MLKL-dependent necroptosis from caspase-dependent apoptosis after RIPK3 activation

## Linking Summary

- New links added: [[RIPK3]], [[RIPK1]], [[Caspase-8]], [[NLRP3]], [[Pyroptosis]], [[ACSL4]], [[Autophagy]], [[TNFα]], [[Inflammation]], [[Inflammasome]], [[Ferroptosis]], [[Necroptosis]], [[Sirtuin-Caspase Crosstalk]]
- Suggested new entity notes to create: [[DAMPs]], [[necrosome]], [[PANoptosis]]
- Strong connections to strengthen: [[MLKL]] ↔ [[RIPK3]], [[MLKL]] ↔ [[NLRP3]], [[MLKL]] ↔ [[ACSL4]]
- Source enrichment (2026-09-14): [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]] — MLKL regulation by BRD4, HSP90, TAM kinases, and RIPK1; MLKL-pore-independent execution routes. New links: [[BRD4]], [[HSP90β]], [[TAM Kinases]].
- Source enrichment (2026-09-14): [[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green 2014]] — 2014-era pseudokinase status; MLKL-KO protection in cerulein pancreatitis; necrosulfonamide as first direct MLKL inhibitor. New links: [[Necrosulfonamide]], [[Pancreatitis]].
- Source enrichment (2026-11-19): [[_document_ - FLIP the Switch Regulation of Apoptosis and Necroptosis by cFLIP|Tsuchiya et al. 2015]] — RIPK1→RIPK3→MLKL execution sequence with membrane pore formation; requirement of an intact RIPK1–RIPK3–MLKL axis (RIPK3-negative lines resistant); c-FLIP isoform balance as the gate. New links: [[c-FLIP]], [[Ripoptosome]].
- Source enrichment (2026-12-14): [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]] — MLKL required for RIPK3-induced necroptosis but not apoptosis; Q343A and SSEE dominant-active mutants bypass RIPK3 and kill *Drp1* −/− MEFs QVD-insensitively. New links: [[DRP1]], [[Q-VD-OPh]], [[MEF]].
