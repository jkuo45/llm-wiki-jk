---
title: PANoptosis
description: An innate-immune inflammatory cell-death program that combines pyroptosis, apoptosis, and necroptosis in one complex (the PANoptosome) — typically assembled around ZBP1 or TAK1 sensing and unable to be compensated by blocking any single pathway.
protected: false
created: 2026-08-29
updated: 2026-12-02
tags:
  - biological-process
  - cell-death
  - inflammation
  - innate-immunity
url: #
source: #
aliases:
  - PANoptosome-mediated cell death
  - Pyroptosis-apoptosis-necroptosis
---

# PANoptosis

**PANoptosis** is an inflammatory programmed-cell-death paradigm in which the hallmarks of [[Pyroptosis]], [[Apoptosis]], and [[Necroptosis]] occur together, coordinated by a multiprotein assembly called the **[[PANoptosome]]**. Its defining property is non-redundancy: blocking any single pathway does not prevent death, because the three arms are co-assembled rather than sequentially compensating.

## The PANoptosome

Canonical assembly is nucleated by innate-immune sensors — classically the Z-nucleic-acid sensor **[[ZBP1]]** during viral infection, or loss of **TAK1** kinase activity — which recruits [[RIPK1]], [[RIPK3]], [[Caspase-8]], and [[Caspase-1]] (with FADD and ASC) into one complex. The result combines:

- gasdermin pore formation (pyroptotic arm),
- executioner caspase activation (apoptotic arm), and
- MLKL phosphorylation and membrane rupture (necroptotic arm).

ZBP1–RIPK3 recruitment can activate the [[NLRP3]] inflammasome directly, tying PANoptosis to interferon-driven and viral DNA-sensing contexts; TAK1 inhibition (e.g., by Yersinia effectors) converts the same complex into a death switch.

## Evidence from infection models

Four pathogens — [[Influenza A Virus]], [[Vesicular Stomatitis Virus]], *S.* Typhimurium and *L. monocytogenes* — each activate pyroptosis (caspase-1 and gasdermin D cleavage), extrinsic apoptosis (caspase-8/3/7 cleavage) and necroptosis (MLKL phosphorylation) in the same macrophage population. Genetic dissection shows the three arms are co-required:

- Loss of pyroptotic molecules alone (caspase-1/11 or gasdermin D) partially protects against *S.* Typhimurium; loss of [[MLKL]], [[RIPK3]] or caspase-8 alone has little effect.
- Casp1/11⁻/⁻Ripk3⁻/⁻Casp8⁻/⁻ macrophages are protected from *S.* Typhimurium- and IAV-induced death; *L. monocytogenes* and VSV death is reduced but not abolished, implicating additional pathways (intrinsic caspase-9 apoptosis for VSV; unidentified for *L. monocytogenes*).
- *S.* Typhimurium pyroptosis does not require [[ZBP1]] or [[TAK1]], so at least one further regulator remains to be identified.

## Why it matters

PANoptosis explains death phenotypes that are neither rescuable by single-pathway blockade nor adequately described by one morphology — severe infectious (influenza, Yersinia), inflammatory, and ischemia-reperfusion contexts. It also explains why pharmacological inhibitors of individual arms (z-VAD, necrostatin-1) fail to protect in these settings, motivating combined or upstream targeting.

## Documents

- [[_document_ - Identification of the PANoptosome Christgen 2020|Christgen et al. 2020 Front Cell Infect Microbiol]]
  - Defines PANoptosis operationally across four pathogens and identifies the PANoptosome; triple-pathway deletion protects against *S.* Typhimurium and IAV but not fully against VSV or *L. monocytogenes*.
- [[_document_ - Detailed Overview of PANoptosomes in Cell Death|Detailed Overview of PANoptosomes in Cell Death (Grok export, 2026)]]
  - Secondary synthesis of the sensor–adaptor–effector architecture, the ZBP1/AIM2/RIPK1/NLRP12 platforms, disease roles and therapeutic targeting; model-generated, use for orientation only.
- [[_document_ - crosstalk_cell_death_mechanisms_s41420-025-02328-9|Crosstalk Among Cell Death Mechanisms (Eskander et al. 2025)]]
  - Cites the PANoptosis framework (ZBP1/TAK1 as master regulators of NLRP3/pyroptosis, apoptosis, and necroptosis) in the pyroptosis–apoptosis crosstalk section.
- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026 Front Immunol]]
  - ZBP1-nucleated PANoptosomes co-activating RIPK3/MLKL necroptosis, caspase-8 apoptosis, and inflammasome-driven pyroptosis during viral infection/cytokine storm; AIM2-nucleated PANoptosomes; roles in sepsis, IBD, and neurodegeneration.

## Connections

- [[ZBP1]] — the canonical nucleating sensor
- [[RIPK1]] / [[RIPK3]] / [[Caspase-8]] — the shared core recruited into the PANoptosome
- [[Caspase-1]] / [[NLRP3]] — the pyroptotic/inflammasome arm
- [[MLKL]] — the necroptotic arm
- [[Pyroptosis]] / [[Apoptosis]] / [[Necroptosis]] — the three co-executed programs
- [[TAK1]] — loss of TAK1 activity licenses assembly
- [[Inflammation]] — the physiological outcome; highly DAMP/PAMP driven
- [[Sirtuin-Caspase Crosstalk]] — PANoptosis is the limiting case where caspase-regulator switches (caspase-8 rheostat, caspase-1/Parkin) are bypassed entirely

## Linking Summary

- New links added: [[ZBP1]], [[RIPK1]], [[RIPK3]], [[Caspase-8]], [[Caspase-1]], [[NLRP3]], [[MLKL]], [[Pyroptosis]], [[Apoptosis]], [[Necroptosis]], [[Sirtuin-Caspase Crosstalk]], [[Inflammasome]]
- Suggested new entity notes to create: [[PANoptosome]] (created 2026-09-14), [[TAK1]], [[ASC]]
- Strong connections to strengthen: [[PANoptosis]] ↔ [[ZBP1]], [[PANoptosis]] ↔ [[RIPK3]], [[PANoptosis]] ↔ [[NLRP3]]
- Source enrichment (2026-09-14): [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]] — ZBP1- and AIM2-nucleated PANoptosomes; co-execution of necroptosis/apoptosis/pyroptosis. New links: [[PANoptosome]], [[AIM2]].
