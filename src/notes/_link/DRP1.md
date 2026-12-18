---
title: DRP1
description: Dynamin-Related Protein 1 is the cytosolic dynamin-like GTPase that mediates mitochondrial fission, recruited to mitochondria by MFF/MID49/MID51/FIS1 adaptors.
created: 2026-07-04
updated: 2026-12-14
tags:
  - protein
  - mitochondria
  - gtpase
aliases:
  - DNM1L
  - Dynamin-Related Protein 1
---

# DRP1

**DRP1** (Dynamin-Related Protein 1; gene *DNM1L*) is a cytosolic dynamin-like GTPase that executes [[Mitochondrial Fission|mitochondrial fission]] in mammals. Recruited to the [[Outer Mitochondrial Membrane|outer mitochondrial membrane]] by adaptor proteins, it oligomerizes into a ring, hydrolyzes GTP, and severs the organelle. Balanced against [[MFN1|MFN1]]/[[MFN2|MFN2]]/[[OPA1|OPA1]]-mediated [[Mitochondrial Fusion|fusion]], DRP1 controls mitochondrial morphology, [[Mitophagy]], and [[Apoptosis]], and is implicated in [[Parkinson's Disease]], [[Atherosclerosis]], [[Left Ventricular Hypertrophy]], and [[Cancer]].

## Structure and Domains

DRP1 contains an N-terminal GTPase domain, a middle domain, a variable (B-insert) domain, and a C-terminal GTPase-effector domain (GED). It is recruited from the [[Cytosol|cytosol]] to mitochondria by OMM adaptors [[MFF]], [[MID49]], [[MID51]], and [[FIS1]], forming a ring-like structure that constricts the organelle. After DRP1, [[DNM2|Dynamin 2 (DNM2)]] assembles at the constriction site to complete division (though DRP1 alone can constrict and sever, making DNM2 dispensable).

## Initiation by ER and Actin

Fission is initiated where [[Endoplasmic Reticulum|ER]] tubules contact mitochondria, reducing diameter to ~150 nm. The ER-bound formin [[INF2|Inverted Formin 2 (INF2)]] and mitochondria-anchored Spire1C drive actin assembly for constriction. [[Inner Mitochondrial Membrane|IMM]] constriction is [[Calcium|Ca2+]]-dependent, and [[Cardiolipin]] binds DRP1 to stimulate its oligomerization and GTPase activity.

## Regulation

> [!info] Source: [[_document_ - The role of mitochondrial dynamics in disease]]
> DRP1 is the key mediator of mitochondrial fission, recruited to the OMM by adaptors [[MFF]], [[FIS1]], [[MID49]], and [[MID51]]. It is regulated by multiple post-translational modifications: phosphorylation at Ser616 (stimulatory) and Ser637 (inhibitory) by kinases including [[PKA]], [[AMPK]], and [[SIRT]]. However, Ser637 phosphorylation can paradoxically promote fission in podocytes under high glucose, and Ser637 phosphorylation may promote subsequent Ser616 phosphorylation — indicating context-dependent regulation where no single modification determines outcome.

- **[[CDK1]]/[[Cyclin B]]** phosphorylates DRP1 at Ser585 during mitosis, promoting fission.
- **[[ERK|ERK2 (MAPK1)]]** phosphorylates DRP1 at Ser616, activating fission — a central node in [[MAPK|MAPK]]-driven tumor growth.
- **[[Protein Kinase A]]** phosphorylates DRP1 at Ser637, retaining it cytosolic and inhibiting fission during starvation.
- **[[Calcineurin]]** dephosphorylates Ser637, enabling mitochondrial translocation and fission.
- **SUMOylation** by MAPL stabilizes ER–mitochondrial contacts and promotes cytochrome c release in apoptosis.
- **S-nitrosylation** (by [[Nitric Oxide|nitric oxide]]) and **O-GlcNAcylation** increase fission activity.
- **[[Ubiquitination]] by [[Parkin]]** targets DRP1 for proteasomal degradation.

## Pathological Significance

- **[[Parkinson's Disease]]** — excess fission via OPA1 cleavage and DRP1 hyperphosphorylation; DRP1 inhibition reduces fragmentation and ROS in sporadic PD.
- **[[Atherosclerosis]]** — DRP1 inhibition (or [[Mdivi-1]]) reduces endothelial dysfunction and lesion progression.
- **[[Left Ventricular Hypertrophy]]** — DRP1 is upregulated; Mdivi-1 ameliorates dysfunction.
- **[[Cancer]]** — ERK/DRP1 Ser616 signaling and hypoxia-driven DRP1 promote tumorigenesis and [[Metastasis|metastasis]]; [[Mdivi-1]] attenuates migration.

## Role in necroptosis

> [!info]
> Source: [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]]
> In immortalized *Drp1* −/− MEFs bearing 4HT-inducible RIPK3-gyrase, coumermycin dimerization of [[RIPK3]] killed cells even in the presence of [[Q-VD-OPh]], and dominant-active [[MLKL]] mutants (Q343A or SSEE) likewise killed *Drp1* −/− MEFs in a QVD-insensitive manner. [[Mdivi-1]] did not improve survival or clonogenicity after RIPK3 dimerization. *Drp1* −/− MEFs died more slowly from TNF plus SMAC-mimetic apoptosis (onset 48 h vs 24 h in WT; restored by doxycycline-induced DRP1) and lacked detectable endogenous RIPK3 and MLKL, so DRP1 loss delays apoptosis rather than blocking it, and reduced killing with MLKL alone is partly explained by missing RIPK3. These results argue that the proposed [[PGAM5]]–DRP1–mitochondrial fragmentation axis is dispensable for necroptosis downstream of MLKL.

## Documents

- [[_document_ - Mitochondrial Fusion and Fission The fine-tune balance for cellular homeostasis|Mitochondrial Fusion and Fission review]]
  - Details DRP1 domains, adaptor recruitment, ER/actin initiation, multi-site regulation, and disease roles.
- [[_document_ - The role of mitochondrial dynamics in disease]]
  - Comprehensive review of DRP1 as the central fission mediator, its adaptor recruitment (MFF/FIS1/MID49/MID51), context-dependent post-translational modifications, and roles in CVD, neurodegeneration, cancer, and lung disease.
- [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]]
  - DRP1 is dispensable for RIPK3- and MLKL-dependent necroptosis; DRP1 loss delays caspase-8-dependent apoptosis but does not block it.

## Connections

- [[Mitochondrial Fission]] — DRP1 is the central fission GTPase.
- [[MFF]] / [[MID49]] / [[MID51]] / [[FIS1]] — OMM adaptors recruiting DRP1.
- [[DNM2]] — Completes scission after DRP1.
- [[INF2]] — ER formin initiating constriction.
- [[Cardiolipin]] — Activates DRP1 oligomerization.
- [[ERK]] — Ser616 phosphorylation activates DRP1.
- [[Parkin]] — Ubiquitylates DRP1 for degradation.
- [[Mdivi-1]] — Selective DRP1 inhibitor used in disease studies; fails to block RIPK3-dimerization-induced necroptosis in [[MEF|MEFs]].
- [[Necroptosis]] — proposed DRP1-dependent execution via PGAM5 dephosphorylation at Ser637; direct genetic and pharmacological tests in MEFs show DRP1 is dispensable.
- [[PGAM5]] — mitochondrial phosphatase proposed to activate DRP1 for necroptosis; the DRP1 arm was not required in RIPK3-dimerized or dominant-active MLKL MEFs.
- [[Mitochondrial Fusion]] — Opposing process.
- [[AMPK]] — Phosphorylates DRP1 in context-dependent manner.
- [[PKA]] — Phosphorylates DRP1 at inhibitory sites (Ser637).
- [[Heart Failure]] — DRP1 upregulated; DRP1 deletion causes lethal heart defects.
- [[Alzheimer's Disease]] — DRP1/Ser616 phosphorylation increased; S-nitrosylation triggers fission.

> [!important] Fission licenses miMOMP-SASP without controlling arrest
> Only fragmented mitochondria in senescent cells are BAX6A7+ / Cyt-c-negative and release [[mtDNA]] (Victorelli et al. *Nature* 2023). [[MFN2]] knockdown or CCCP-induced fission increases BAX activation, cytosolic mtDNA foci, and [[SASP|IL-6 / IL-8 / IL-1β]] with no change in [[p16INK4A|p16]] / [[p21 CIP1|p21]]. Senescent hyperfusion is therefore protective — it homogenizes [[Bcl-2]] and limits [[Minority MOMP]].

- [[BAX]] / [[BAK]] — Effectors that execute fission-associated miMOMP pores.
- [[cGAS]] / [[STING]] — DNA sensors downstream of fission-driven mtDNA release.
- [[RIG-I]] / [[MDA5]] / [[MAVS]] — RNA sensors for fission-driven mt-dsRNA release (*Nat Commun* Dec 2025).
- [[Mdivi-1]] — Tool DRP1 inhibitor; SASP-separation in vivo not yet demonstrated.

## Linking Summary

- New links added: [[Mitochondrial Fission]], [[Mitochondrial Fusion]], [[Outer Mitochondrial Membrane]], [[MFF]], [[MID49]], [[MID51]], [[FIS1]], [[DNM2]], [[INF2]], [[Endoplasmic Reticulum]], [[Calcium]], [[Cardiolipin]], [[Cytosol]], [[CDK1]], [[Cyclin B]], [[ERK]], [[Protein Kinase A]], [[Calcineurin]], [[MAPK]], [[Nitric Oxide]], [[Parkin]], [[Ubiquitination]], [[Mitophagy]], [[Apoptosis]], [[Parkinson's Disease]], [[Atherosclerosis]], [[Left Ventricular Hypertrophy]], [[Cancer]], [[Metastasis]], [[Mdivi-1]]
- Strong connections to strengthen: [[DRP1]] ↔ [[Mitochondrial Fission]], [[DRP1]] ↔ [[ERK]], [[DRP1]] ↔ [[Mdivi-1]]
- Document-enriched connections: [[DRP1]] ↔ [[AMPK]], [[DRP1]] ↔ [[PKA]], [[DRP1]] ↔ [[Heart Failure]], [[DRP1]] ↔ [[Alzheimer's Disease]]
- Source enrichment (2026-12-14): [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]] — DRP1 dispensable for RIPK3- and MLKL-driven necroptosis; DRP1 loss delays apoptosis; Mdivi-1 fails to protect. New links: [[Necroptosis]], [[RIPK3]], [[MLKL]], [[PGAM5]], [[Q-VD-OPh]], [[MEF]].
