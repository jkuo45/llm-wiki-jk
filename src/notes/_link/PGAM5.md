---
title: PGAM5
description: Phosphoglycerate mutase family member 5 (PGAM5) — a mitochondrial serine/threonine phosphatase at the crossroads of mitophagy and necroptosis; it stabilizes PINK1 for mitophagy and anchors the necrosome to activate Drp1-driven fission and cell rupture.
protected: false
created: 2026-08-29
updated: 2026-12-14
tags:
  - protein
  - mitochondria
  - mitophagy
  - necroptosis
url: #
source: #
aliases:
  - Phosphoglycerate Mutase Family Member 5
  - PTPMT1
---

# PGAM5

**PGAM5** (phosphoglycerate mutase family member 5) is a mitochondrial inner-membrane serine/threonine phosphatase with a split personality: the same protein serves **mitophagy** (cell preservation) and **necroptosis** (cell destruction), depending on which complex recruits it. It is the molecular hinge between [[Mitophagy]] and [[Necroptosis]].

## Role in mitophagy

- PGAM5 **stabilizes [[PINK1]]** on the damaged mitochondrial outer membrane and can attach to [[LC3]] proteins, supporting PINK1/[[Parkin]]-mediated mitophagy via a [[DRP1]]-dependent route.
- The **RIPK3–PGAM5–[[DRP1]] pathway** induces mitochondrial fission, which is a prerequisite for segregating damaged mitochondria and enacting mitophagy — the cell-preservation choice under moderate damage.
- PGAM5 is accordingly described as an important regulator of PINK1-dependent mitophagy that protects cells from necroptosis (e.g., ischemia-reperfusion heart models, where PGAM5 inhibition reduces necroptosis via Drp1 suppression).

## Role in necroptosis

- In the necroptosis cascade, PGAM5 **acts as an anchor for the necrosome** ([[RIPK1]]/[[RIPK3]]/[[MLKL]] complex), facilitating pore formation and lytic death.
- Downstream of phosphorylated [[RIPK3]] (e.g., ischemia-reperfusion injury), PGAM5 activates [[DRP1]] — driving the mitochondrial fission that accompanies necroptotic rupture.
- PGAM5 is a direct [[RIPK3]] substrate and bifunctional [[DRP1]] regulator: it dephosphorylates Drp1-Ser637 to release autoinhibition and facilitates Ser616 phosphorylation, jointly driving fission, MMP collapse, ATP depletion, and mtROS burst.
- A second execution arm is [[CypD]]-mPTP: [[RIPK3]]-upregulated PGAM5 enhances CypD phosphorylation, prolongs mPTP opening, and triggers necroptosis in parallel to [[MLKL]] pores (cardiac microvascular I/R, bromocriptine models).
- PGAM5 also converges diverse necrosis triggers beyond TNF-a (t-butyl hydroperoxide, H2O2, calcium ionophore A23187) and promotes RIPK1-PANoptosome activity via [[RIPK1]] phosphorylation in subarachnoid hemorrhage models.

> [!info]
> Source: [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]]
> This study did not re-test PGAM5 directly; it cites Murphy et al. 2013 (ref 24), in which shRNA knockdown of PGAM5 did not protect WT MEFs or L929 cells from TNF plus SMAC-mimetic plus QVD necroptosis. Instead, Moujalled et al. tested the downstream step directly: *Drp1* −/− MEFs still died in a QVD-insensitive manner after RIPK3-gyrase dimerization, dominant-active MLKL (Q343A/SSEE) killed *Drp1* −/− MEFs, and Mdivi-1 did not protect. Because the PGAM5–DRP1–mitochondrial fragmentation axis was proposed to be obligatory downstream of MLKL, these results make that module dispensable in this MEF system.

> [!important]
> Direction depends on damage severity: mild stress → PGAM5 supports PINK1/Parkin mitophagy and cell survival; severe stress or specific stimuli → the same PGAM5–Drp1 axis serves necrosome-mediated lysis. Some studies contest the PGAM5–Drp1 link, so the exact split remains under investigation.

> [!warning]
> Source: Exp Mol Med 2025 Qi et al.; iScience 2024 He et al. 111539; Mitochondrial Dysfunction at Crossroads of Necroptosis 2025
> Species and context limits: PGAM5 knockdown does not affect TNF-a necroptosis in murine BMDMs (Moriwaki et al.) or FADD-deficient Jurkat with Drp1 inhibition (Maeda et al.); protection is strong in human epithelial, hepatocyte, cardiac, endothelial, and neuronal models but weak in murine immune cells. Proposed explanation is requirement for the human-only short splice form PGAM5-S. Alternative Drp1 routes (TREM-1/mTOR-Ser616, FUNDC1-mitophagy-MLKL) can bypass PGAM5.

## Supplemental research (2024–2026)

- Diabetic podocytopathy (Kang et al. 2024): RIPK3-PGAM5-Drp1 drives mitochondrial dysfunction and albuminuria.
- LPS acute lung injury (Zhu et al. 2022): NR4A1 inhibits Opa1-mediated fusion and activates PGAM5-related necroptosis.
- Aluminum-induced PC12 necroptosis (Zhang et al. 2023): RIP3-PGAM5-Drp1 axis confirmed.
- Lipid-overload renal tubular necroptosis (Sang et al. 2022): PGAM5-DRP1 fission/mitophagy flux.
- Vascular dementia PC12/rat (2025): PGAM5 hyperactivation drives excess Drp1 fission and RIPK1/RIPK3/MLKL signaling; inhibition restores fusion and cognition.
- First specific inhibitor (J Adv Res 2026): Plantainoside D binds PGAM5, inhibits phosphatase activity and oligomerization, restores mitochondrial homeostasis, blocks necroptosis; protective in acute pancreatitis acinar necrosis, autoimmune hepatitis, acute kidney injury, myocardial I/R, lung fibrosis, and high-IOP retinal ganglion injury.
- Ferroptosis crosstalk (Cell Death Dis 2026 Ma et al.): PGAM5 dysregulation upregulates NRF2-FSP1 via AMPK, protecting against ferroptosis — U-shaped dosing caution for inhibitors.

## Documents

- [[_document_ - crosstalk_cell_death_mechanisms_s41420-025-02328-9|Crosstalk Among Cell Death Mechanisms (Eskander et al. 2025)]]
  - PGAM5 as the mitophagy↔necroptosis hinge: necrosome anchoring, RIPK3–PGAM5–Drp1 fission, PINK1-stabilizing mitophagy, and the severity-dependent fate switch.
- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026 Front Immunol]]
  - RIPK3-phosphorylated PGAM5 dephosphorylates Drp1 to promote mitochondrial fission and amplify the death signal in ischemia-reperfusion and neurodegenerative disease.
- [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]]
  - Questions whether PGAM5-dependent Drp1 dephosphorylation and mitochondrial fragmentation are obligatory for necroptosis; direct tests show DRP1 is dispensable downstream of MLKL.

## Connections

- [[PINK1]] — stabilized on damaged mitochondria by PGAM5 for mitophagy
- [[Parkin]] — downstream E3 ligase of the PGAM5-supported mitophagy pathway
- [[DRP1]] — phosphatase target of PGAM5; Ser637 dephosphorylation plus Ser616 facilitation drives fission for both mitophagy and necroptotic rupture
- [[RIPK3]] — recruits PGAM5 into the necroptosis program; RIPK3–PGAM5–Drp1 axis
- [[MLKL]] — the necrosome output that PGAM5 anchoring facilitates
- [[Mitophagy]] — cell-preservation arm of PGAM5 activity
- [[Necroptosis]] — cell-destruction arm of PGAM5 activity
- [[Mitochondria]] — inner-membrane residence; fission substrate
- [[Sirtuin-Caspase Crosstalk]] — PGAM5 connects the sirtuin-gated mitophagy arm (SIRT1/SIRT3 → PINK1/Parkin) to necroptosis
- [[CypD]] — PGAM5 enhances CypD phosphorylation to prolong mPTP opening, a parallel necroptosis execution arm
- [[OPA1]] — fusion GTPase opposed by PGAM5-Drp1 fission; NR4A1-OPA1-PGAM5 axis in lung injury
- [[FUNDC1]] — hypoxia mitophagy receptor dephosphorylated by PGAM5; alternative Drp1 bypass route
- [[Ferroptosis]] — PGAM5 dysregulation protects via AMPK-NRF2-FSP1, a dosing caution for necroptosis inhibitors
- [[DRP1]] — proposed effector of PGAM5 in necroptosis; DRP1 loss did not block necroptosis in RIPK3-dimerized or dominant-active MLKL MEFs

## Linking Summary

- New links added: [[PINK1]], [[Parkin]], [[DRP1]], [[RIPK3]], [[MLKL]], [[Mitophagy]], [[Necroptosis]], [[Mitochondria]], [[LC3]], [[Sirtuin-Caspase Crosstalk]]
- Supplemental links added 2026-09-03: [[CypD]], [[OPA1]], [[FUNDC1]], [[Ferroptosis]]
- Suggested new entity notes to create: [[MFN1]], [[necrosome]], [[Plantainoside D]], [[PGAM5-S]]
- Source enrichment (2026-09-14): [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]] — RIPK3–PGAM5–Drp1 fission arm in I/R and neurodegeneration.
- Source enrichment (2026-12-14): [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]] — PGAM5 not retested; downstream DRP1 shown dispensable for RIPK3/MLKL necroptosis, questioning the PGAM5–DRP1 obligatory model.
- Strong connections to strengthen: [[PGAM5]] ↔ [[PINK1]], [[PGAM5]] ↔ [[DRP1]], [[PGAM5]] ↔ [[RIPK3]]
