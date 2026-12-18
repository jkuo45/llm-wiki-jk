---
title: Immunogenic Cell Death
description: Functional class of regulated cell death that elicits antigen-specific adaptive immunity through surface calreticulin exposure, extracellular ATP, HMGB1 release and type I interferon; documented mainly for apoptotic and mixed death in cancer therapy.
protected: false
created: 2026-12-07
updated: 2026-12-07
tags: [biological-process, cell-death, immunology, cancer, innate-immunity]
url: #
source: #
aliases: [ICD, Immunogenic apoptosis]
---

# Immunogenic Cell Death

**Immunogenic cell death (ICD)** is a functional classification of regulated cell death in which dying cells emit sufficient adjuvant signals and antigen to prime an antigen-specific adaptive immune response. It is defined by its immunological outcome, not by morphology: ICD-competent cells can be apoptotic in ultrastructure, and lytic death is neither necessary nor sufficient for it.

The operational definition used in the field is the vaccination assay. Dying cells injected into an immunocompetent host should confer protection against a subsequent challenge with the same viable tumor cells, and that protection should be lost when [[CD8 T cells]] are depleted. Cell-surface exposure of [[Calreticulin]], extracellular [[ATP]] and released [[HMGB1]] are correlative biomarkers, not validated surrogate endpoints.

## Mechanism

ICD requires both **antigenicity** (tumor antigens, ideally neoantigens, presented on MHC class I) and **adjuvanticity** (signals that mature antigen-presenting cells). The adjuvant component is the better characterized.

### Adjuvant signals

- **Calreticulin exposure.** An ER-resident chaperone translocates to the plasma membrane, where it acts as an eat-me and maturation signal for [[Dendritic cells|Dendritic Cells]] through the CD91/LRP1 receptor. Translocation depends on [[Endoplasmic Reticulum Stress]] and the [[PERK]]–eIF2α arm of the [[Unfolded Protein Response]], with a caspase-8/BAP31-dependent route described for some stimuli.
- **Extracellular ATP.** Secreted by autophagy-dependent lysosomal exocytosis and pannexin-1 hemi-channels, ATP acts on purinergic receptors on dendritic cells and drives [[NLRP3]]-dependent [[IL-1β]] maturation, which is required for efficient CD8 T-cell priming in mouse models.
- **HMGB1 release.** The nuclear protein [[HMGB1]] is released late, often at membrane permeabilization, and signals through TLR4 on dendritic cells. Apoptotic chromatin retains HMGB1 unless the cell undergoes secondary necrosis, which is one reason in-vitro apoptosis readouts can overestimate immunogenicity.
- **Type I interferon.** [[Type I Interferon|Type I IFN]] produced by dying cells and by sensing cells acts through the IFNAR axis to support dendritic-cell maturation and cross-presentation; [[cGAS-STING Pathway]] and TLR3 sensing of released nucleic acids contribute.
- **Other DAMPs.** Nucleic acids, IL-1α, and annexin A1/FPR1 signaling have been implicated as additional adjuvants.

### Antigen processing

Dendritic cells engulf dying-cell material, mature, and cross-present antigen to CD8 T cells in draining lymph nodes. The outcome is clonal expansion, IFN-γ production, and memory. [[Antigen Presentation]] machinery and the availability of neoantigens therefore set a ceiling that adjuvant signals cannot exceed.

### Regulatory checkpoints

Immunogenicity is suppressed by [[Efferocytosis]] and [[Phosphatidylserine]] recognition, by TGF-β and IL-10 in the [[Tumor Microenvironment]], and by checkpoint ligands such as PD-L1 on dying or bystander cells. The same death can be immunogenic or tolerogenic depending on the clearance context and the maturation state of the phagocyte.

## Inducers and contexts

Experimentally documented ICD inducers include anthracyclines (doxorubicin, mitoxantrone), oxaliplatin (in contrast to cisplatin, which is generally non-immunogenic in these assays), bortezomib, some forms of [[Radiotherapy]], photodynamic therapy, oncolytic viruses, and hyperthermia. Infection with certain pathogens and vaccination with killed organisms can also be immunogenic. Not every inducer of the same morphological death is ICD-competent, which shows that the stress state and the emitted signals, not the death pathway name, determine the outcome.

## Relationship to other death modalities

- [[Apoptosis]] is typically tolerogenic when cleared efficiently, but a subset of apoptotic deaths is ICD-competent. The "silent by default" label applies to the clearance outcome, not to apoptosis as such.
- [[Necroptosis]], [[Pyroptosis]] and [[Ferroptosis]] are lytic and inflammatory, and inflammatory death is often assumed to be immunogenic. The two properties are separable: DAMP release drives innate [[Inflammation]], while adaptive immunity additionally requires antigen cross-presentation and appropriate maturation signals. Necroptotic and ferroptotic tumor-cell death can support anti-tumor immunity in some models, but direct vaccination-assay evidence is less complete than for ICD-competent chemotherapy.
- [[Efferocytosis]] of dying cells can convert an immunogenic stimulus into a tolerogenic one if uptake is rapid and the phagocyte is immature.

## Pathology and clinical relevance

In oncology, ICD is one mechanism by which [[Chemotherapy]] and radiotherapy can produce immune-dependent, abscopal effects, and it is a rationale for combining cytotoxic therapy with checkpoint blockade. Biomarker panels (surface calreticulin, extracellular ATP, HMGB1) are measured in some trials, but no ICD biomarker is qualified as a predictive endpoint for human benefit. In chronic inflammation and autoimmunity, the same adjuvant signals can promote antigen-specific autoimmunity when self-antigens are presented in an immunogenic context, so ICD is not intrinsically beneficial.

## Limits and controversies

- The term is sometimes applied to any lytic or inflammatory death, which dilutes it. The vaccination assay remains the discriminator.
- Mouse vaccination assays may not translate to the immunosuppressive human tumor microenvironment.
- In-vitro immunogenicity assays omit phagocytes, serum factors, and the full immune repertoire, and can give discordant results.
- Whether human tumors undergo clinically meaningful ICD during standard therapy is not quantified for most regimens.
- Ferroptosis and pyroptosis as ICD forms remain incompletely characterized relative to chemotherapy-induced apoptosis.

## Documents

- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026, necroptosis network review]]: notes that necroptotic tumor cells release DAMPs that can promote immunogenic cell death and antitumor immunity, with a context-dependent dual role in therapy resistance.
- [[_document_ - Detailed Overview of PANoptosomes in Cell Death|Detailed Overview of PANoptosomes in Cell Death]]: describes cancer as context-dependent, with PANoptosis able to promote antitumor immunity and immunogenic cell death in some settings while driving tumorigenic inflammation in others.
- [[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green 2014, Necroptosis]]: includes a section titled "Why preserve an immunogenic cell death?" on the evolutionary rationale for an immunogenic death mode.
- [[_document_ - Ivermectin, a potential anticancer drug derived from an antiparasitic drug|Ivermectin anticancer review]]: reports that ivermectin-enhanced HMGB1 release in a breast-cancer microenvironment promotes immune-cell-mediated immunogenic death and inflammatory reactions.

## Connections

- [[Calreticulin]] — the principal surface adjuvant signal; its ER-to-membrane translocation is the most reproducible ICD marker.
- [[ATP]] — secreted adjuvant acting through purinergic receptors and NLRP3/IL-1β on dendritic cells.
- [[HMGB1]] — late-released nuclear DAMP signaling through TLR4; retained in apoptotic chromatin and released on secondary necrosis.
- [[Type I Interferon]] / [[cGAS-STING Pathway]] — sensing of released nucleic acids supporting dendritic-cell activation and cross-priming.
- [[Dendritic cells|Dendritic Cells]] / [[Antigen Presentation]] / [[CD8 T cells]] — the effector axis that defines the adaptive outcome.
- [[Apoptosis]] — the morphological context in which ICD was first demonstrated; immunogenicity is a subset, not a property of all apoptosis.
- [[Necroptosis]] / [[Pyroptosis]] / [[Ferroptosis]] — lytic, inflammatory deaths with context-dependent immunogenicity.
- [[Efferocytosis]] / [[Phosphatidylserine]] — clearance signals that can suppress immunogenicity.
- [[Tumor Microenvironment]] / [[Cancer]] / [[Chemotherapy]] / [[Radiotherapy]] — the translational setting.
- [[Inflammation]] — innate consequence that is necessary but not sufficient for the adaptive outcome.

## Linking Summary

- New entity note in `cell-death/` resolving an orphan link from the 07_Dec_2026 task output on cell-fate routing in aging.
- New links added: [[Calreticulin]], [[ATP]], [[HMGB1]], [[Type I Interferon]], [[cGAS-STING Pathway]], [[NLRP3]], [[IL-1β]], [[Endoplasmic Reticulum Stress]], [[Unfolded Protein Response]], [[PERK]], [[Dendritic cells|Dendritic Cells]], [[Antigen Presentation]], [[CD8 T cells]], [[Efferocytosis]], [[Phosphatidylserine]], [[Tumor Microenvironment]], [[Apoptosis]], [[Necroptosis]], [[Pyroptosis]], [[Ferroptosis]], [[Chemotherapy]], [[Radiotherapy]], [[Cancer]], [[Inflammation]].
- Suggested new entity notes to create: none mandatory; [[Vaccination Assay]] and [[Neoantigens]] would sharpen the operational definition.
- Strong connections to strengthen: [[Immunogenic Cell Death]] ↔ [[Calreticulin]]; [[Immunogenic Cell Death]] ↔ [[Dendritic cells|Dendritic Cells]]; [[Immunogenic Cell Death]] ↔ [[Efferocytosis]] (immunogenic vs tolerogenic clearance).
