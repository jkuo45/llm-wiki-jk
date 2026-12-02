---
title: PANoptosome
description: The PANoptosome is the multiprotein complex that co-assembles pyroptosis, apoptosis, and necroptosis — nucleated by sensors such as ZBP1, AIM2, or loss of TAK1 — producing PANoptosis that single-pathway inhibitors cannot block.
protected: false
created: 2026-09-14
updated: 2026-12-02
tags: [protein-complex, cell-death, inflammation, innate-immunity]
url: #
source: #
aliases: [PANoptosome complex]
---

# PANoptosome

The **PANoptosome** is the supramolecular signaling complex that coordinates [[PANoptosis]] — the simultaneous execution of [[Pyroptosis]], [[Apoptosis]], and [[Necroptosis]]. Its defining feature is non-redundancy: because the three lethal arms are co-assembled in one platform, blocking any single pathway does not prevent death.

## Composition and nucleation

- **Shared core:** [[RIPK1]], [[RIPK3]], [[FADD]], and [[Caspase-8]] — the death-receptor/necroptosome machinery.
- **Pyroptotic arm:** [[Caspase-1]], [[NLRP3]], and ASC (PYCARD); gasdermin pore formation.
- **Apoptotic arm:** caspase-8–dependent executioner caspases.
- **Necroptotic arm:** RIPK3-phosphorylated [[MLKL]] and membrane rupture.

Nucleation is triggered by innate-immune sensors:
- **[[ZBP1]]** senses viral/endogenous Z-nucleic acids and assembles a PANoptosome during viral infection or cytokine storm, directly linking the ZBP1–RIPK3 axis to co-activated death.
- **[[AIM2]]** nucleates PANoptosomes in response to distinct pathogens.
- **Loss of [[TAK1]]** kinase activity (e.g. via *Yersinia* effectors) converts the same signaling platform into a death switch.
- Cytokines, bacterial components, and viral nucleic acids can all serve as upstream triggers.

> [!info]
> Source: [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]]
> The review frames PANoptosomes as the point where cell-death crosstalk becomes an integrated network rather than parallel pathways: ZBP1-nucleated complexes simultaneously activate RIPK3/MLKL necroptosis, caspase-8-dependent apoptosis, and inflammasome-driven pyroptosis. PANoptosis is implicated in bacterial sepsis, inflammatory bowel disease, and neurodegenerative disorders.

## Assembly evidence (Christgen 2020)

The complex was resolved biochemically by co-immunoprecipitation (Christgen et al. 2020):

- **Overexpression system (HEK293T)** — FLAG-[[NLRP3]] pulldown recovered [[ZBP1]], [[RIPK3]] and [[RIPK1]] individually; [[RIPK3]] pulldown from cells expressing all three arms recovered [[Caspase-8]], [[ASC]], [[RIPK1]], [[NLRP3]] and [[ZBP1]] in one complex.
- **Endogenous system (BMDMs)** — [[TAK1]] inhibition ([[5Z-7-oxozeaenol]]) plus [[LPS]] killed wild-type but not Ripk3⁻/⁻Casp8⁻/⁻ or Casp1/11⁻/⁻Ripk3⁻/⁻Casp8⁻/⁻ macrophages. Because rapid death/proteolysis destroyed the complex, the pan-caspase inhibitor zVAD-fmk was required; [[RIPK1]] or [[ASC]] pulldown then recovered RIPK1, NLRP3, ASC, caspase-8 and [[FADD]].
- **Stimulus dependence** — IAV, VSV, *S.* Typhimurium and *L. monocytogenes* each activate all three arms, but the authors propose that PANoptosome composition varies with the triggering sensor while using a conserved set of homotypic-interaction domains ([[Death Domain|DEATH]], [[Death Effector Domain|DED]], [[CARD]], [[Pyrin Domain|PYRIN]], [[RHIM]]) as the assembly interfaces.
- **Accessory factors** — [[Caspase-6]] promotes IAV-induced PANoptosis by facilitating the ZBP1–RIPK3 interaction within the ZBP1 PANoptosome; its role in other stimuli is untested.

> [!warning]
> Not every PANoptosome is TAK1- or ZBP1-dependent: *S.* Typhimurium activates pyroptosis independently of both, implying at least one unidentified upstream regulator.

## Context-specific platforms

Different sensors nucleate compositionally distinct PANoptosomes, with a shared core of NLRP3, ASC, caspase-1, caspase-8, RIPK1 and RIPK3:

- **ZBP1-PANoptosome** — IAV, nuclear-export inhibition plus IFN, viral Z-nucleic acids; adds caspase-6 as a scaffold.
- **AIM2-PANoptosome** — HSV-1, *Francisella novicida*, other cytosolic DNA; AIM2 coordinates pyrin and ZBP1 sensing.
- **RIPK1-PANoptosome** — *Yersinia* infection or [[TAK1]] inhibition plus LPS.
- **NLRP12-PANoptosome** — heme plus PAMPs in hemolytic settings.

These compositions come from different studies and stimuli and should not be read as a single consensus; NLRC5 and a JAK/STAT–[[IRF1]]–[[iNOS]]–NO route are additional, less-established triggers.

## Therapeutic implication

Because the arms are co-assembled, single-pathway inhibitors ([[Z-VAD-FMK]], [[Necrostatin-1]]) often fail in PANoptotic settings. Effective intervention is expected to require targeting shared upstream sensors (e.g. [[ZBP1]], [[AIM2]]) or core platform components rather than individual death executors.

## Documents

- [[_document_ - Identification of the PANoptosome Christgen 2020|Christgen et al. 2020 Front Cell Infect Microbiol]]
  - Co-immunoprecipitation defines the PANoptosome: NLRP3/ASC/caspase-1, caspase-8/FADD, RIPK1/RIPK3 and ZBP1 in one complex, assembled after IAV, VSV, *S.* Typhimurium or *L. monocytogenes* infection and recoverable from TAK1-inhibited macrophages only when caspases are blocked with zVAD-fmk.
- [[_document_ - Detailed Overview of PANoptosomes in Cell Death|Detailed Overview of PANoptosomes in Cell Death (Grok export, 2026)]]
  - Secondary synthesis listing the ZBP1-, AIM2-, RIPK1- and NLRP12-PANoptosomes, the sensor–adaptor–effector architecture, disease associations and therapeutic options; model-generated, so treat component lists as provisional.
- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026 Front Immunol]]
  - Describes ZBP1- and AIM2-nucleated PANoptosomes co-activating necroptosis, apoptosis, and pyroptosis; PANoptosis in sepsis, IBD, and neurodegeneration.
- [[PANoptosis]] (entity note)
  - Defines PANoptosis and the PANoptosome; ZBP1/TAK1 nucleation and non-redundancy.

## Connections

- [[PANoptosis]] — the death paradigm the complex executes.
- [[ZBP1]] — canonical nucleating sensor (viral Z-nucleic acids).
- [[AIM2]] — alternative nucleating sensor.
- [[RIPK1]] / [[RIPK3]] / [[FADD]] / [[Caspase-8]] — shared core components.
- [[Caspase-1]] / [[NLRP3]] / [[ASC]] — pyroptotic arm.
- [[MLKL]] — necroptotic arm.
- [[TAK1]] — its loss licenses PANoptosome assembly.
- [[CARD]] / [[Pyrin Domain]] / [[Death Domain]] / [[Death Effector Domain]] / [[RHIM]] — homotypic-interaction modules that hold the platform together.
- [[Caspase-6]] — accessory factor for the ZBP1 PANoptosome.
- [[Inflammation]] — the physiological output; DAMP/PAMP driven.

## Linking Summary

- New entity note in `src/notes/_link/` resolving the orphan [[PANoptosome]] link from [[PANoptosis]] (shared: cell-death / innate immunity / inflammation).
- New links added: [[PANoptosis]], [[Pyroptosis]], [[Apoptosis]], [[Necroptosis]], [[ZBP1]], [[AIM2]], [[RIPK1]], [[RIPK3]], [[FADD]], [[Caspase-8]], [[Caspase-1]], [[NLRP3]], [[ASC]], [[MLKL]], [[TAK1]], [[Inflammation]], [[Z-VAD-FMK]], [[Necrostatin-1]].
- Suggested new entity notes: [[ASC]] (verify), if orphan audit flags it.
- Strong connections to strengthen: [[PANoptosome]] ↔ [[ZBP1]], [[PANoptosome]] ↔ [[PANoptosis]].
- Source enrichment (2026-12-02): [[_document_ - Identification of the PANoptosome Christgen 2020|Christgen et al. 2020]] — first biochemical definition of the complex (NLRP3/ZBP1/RIPK3/RIPK1/caspase-8/ASC/FADD), four pathogenic triggers, zVAD-dependent recovery of the endogenous platform, and domain-based assembly. New links: [[CARD]], [[Pyrin Domain]], [[Death Domain]], [[Death Effector Domain]], [[Caspase-6]], [[5Z-7-oxozeaenol]].
