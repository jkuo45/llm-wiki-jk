---
title: RIPK3
description: Receptor-interacting serine/threonine-protein kinase 3 is the obligatory kinase of necroptosis, recruited by RIPK1 via RHIM-domain amyloid-like assembly and activated by phosphorylation of its own RIPK3 domain; it also drives pyroptosis through caspase-8 inhibition when necroptosis is blocked.
protected: true
created: 2026-07-04
updated: 2026-12-14
tags:
  - protein
aliases: [Receptor-Interacting Serine/Threonine-Protein Kinase 3]

---

# RIPK3

**RIPK3** (receptor-interacting serine/threonine-protein kinase 3) is the obligatory kinase of [[Necroptosis]]. Recruited by [[RIPK1]] via RHIM-domain amyloid-like assembly (or by TRIF/[[ZBP1]] in non-classical necrosomes), it phosphorylates [[MLKL]] to drive membrane-pore formation and lytic death. Overexpression or inducible dimerization of [[RIPK3]] alone suffices for [[MLKL]]-dependent death without [[RIPK1]].

> [!info]
> Source: [[_document_ - Necroptosis a regulated inflammatory mode of cell death|Dhuriya & Sharma 2018]]
> Key phospho-sites: Ser204 (mouse; Ser199 human; S204A blocks death), Ser232 (MLKL-recruitment surface, not kinase activity), Ser227 (permissive MLKL-binding conformation). Kinase-dead truncations form amyloid fibrils; phosphorylation gates RHIM necrosome assembly. Beyond death, [[RIPK3]] scaffolds inflammasome activation (caspase-8 and [[NLRP3]] arms → IL-1β maturation), drives antibacterial/antiviral defense (Yersinia, M. tuberculosis, MCMV/HCMV evasion targets), and is upregulated in liver injury, atherosclerosis, I/R, and neurodegeneration (ALS SOD1-G93A, PD, MS, SCI).

> [!info]
> Source: [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]]
> RIPK3 activation is dominated by RHIM-mediated engagement from [[RIPK1]], [[ZBP1]], or [[TRIF]], but is supplemented by context-specific regulators: [[RSK3]] phosphorylates RIPK3 to promote death in ischemic retinal injury, whereas [[CSNK1G2]] binds and inhibits RIPK3 (linked to male reproductive aging). Some pathogens bypass RHIM entirely — severe fever with thrombocytopenia syndrome virus NSs binds the RIPK3 kinase domain to promote autophosphorylation. RIPK3 also phosphorylates [[CaMKII]] (mitochondrial dysfunction in myocardial I/R, heart failure, neurological injury) and [[PGAM5]] (Drp1-driven fission) beyond [[MLKL]] and the [[Pyruvate Dehydrogenase]] complex.

> [!info]
> Source: [[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green, NEJM 2014]]
> RIPK3 is the *defining* molecule of necroptosis: the 2014 NCD-2012-aligned definition is "necrotic cell death dependent on RIPK3" — not all necrosis. Genetic proofs: deletion of [[FADD]], [[c-FLIP]], or [[Caspase-8]] kills mice at ~e10.5, fully rescued on a RIPK3-deficient background; tissue-specific FADD/caspase-8 loss (keratinocytes, intestinal epithelium) causes disease prevented by RIPK3 ablation. Vaccinia virus is lethal in **RIPK3-deficient** but not wild-type mice. RIPK3 itself can promote inflammation independently of death (via [[Retinoic-acid-inducible protein I-like receptor|RIG-I]] and the [[NLRP3]] [[Inflammasome]]), and glomerular [[Endothelial Cells|endothelial cells]] (unlike tubular cells, mesangial cells, podocytes) express high RIPK3.

> [!info]
> Source: [[_document_ - FLIP the Switch Regulation of Apoptosis and Necroptosis by cFLIP|Tsuchiya et al. 2015]]
> RIPK3 kinase activity is required for the necroptosis that follows cIAP loss or MC159 vFLIP expression, but blocking it is not cleanly protective: the kinase-dead RIPK3 D161N mutant (and RIPK3 inhibitors) blocks necroptosis yet redirects the same [[Ripoptosome]]-like platform toward [[Apoptosis]], a shift enhanced by [[c-FLIP|FLIP_L]] in mouse embryonic fibroblasts. RIPK3 therefore acts as a downstream competence gate whose inhibition can convert, not simply prevent, death.

> [!info]
> Source: [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]]
> In immortalized [[MEF|MEFs]] expressing 4HT-inducible FLAG-RIPK3-gyrase, coumermycin-induced dimerization killed ~70% of WT, *Mlkl* −/− and *Drp1* −/− cells by 24 h, while induction alone killed few. Pretreatment with [[Q-VD-OPh]] completely protected *Mlkl* −/− MEFs but only partially protected WT and *Drp1* −/− MEFs, showing that RIPK3 dimerization triggers both caspase-dependent [[Apoptosis]] and [[MLKL]]-dependent [[Necroptosis]]; the caspase-independent arm proceeds without [[DRP1]]. Note that *Drp1* −/− MEFs lacked detectable endogenous RIPK3 and MLKL, so direct RIPK3-gyrase induction was required to test RIPK3-driven death in that background.

## Metabolic regulation

Beyond [[MLKL]] phosphorylation, [[RIPK3]] is a metabolic regulator: it activates [[PYGL]], [[GLUL]], and [[GLUD1]], and directly phosphorylates the [[Pyruvate Dehydrogenase]] complex (E3 subunit, Thr135) to increase aerobic respiration and mitochondrial [[ROS]]. This respiratory arm feeds back on the necrosome, so blocking [[Pyruvate]] uptake via the [[MPC]] (e.g. with [[UK5099]]) suppresses TNF-induced [[Necroptosis]] (Yang et al., *Nat Cell Biol* 2018).

## RIPK3-independent necrosis

> [!info]
> Source: [[_document_ - Jog Caricchio 2013 Cell Death Dis PARP-1 estradiol sex bias cell death|Jog & Caricchio 2013, Cell Death Dis 4:e758]]
> H₂O₂-induced necrotic death in both male and female bone marrow-derived macrophages was unaffected by RIP-3 deletion, and RIP-1 inhibition with Necrostatin-1 also did not alter death. In the same system, necrosis was PARP-1-dependent in male cells and PARP-1-independent in female cells. This separates [[PARP1]]-mediated necrosis from classical necroptosis and is consistent with Vanden Berghe et al. 2010, who showed that H₂O₂-induced death does not require RIP-1/3.

## Documents

- [[_document_ - Necroptosis a regulated inflammatory mode of cell death|Dhuriya & Sharma 2018 J Neuroinflammation review]]
  - Sufficiency by overexpression/dimerization; phospho-site map (Ser204/227/232); inflammasome scaffolding; infection and neurodegeneration roles.
- [[_document_ - RIP3 targets pyruvate dehydrogenase complex to increase aerobic respiration in TNF-induced necroptosis|Yang et al. 2018 — RIP3 targets PDC to increase aerobic respiration in TNF-induced necroptosis]]
  - RIPK3 phosphorylates PDC-E3 at Thr135 to drive aerobic respiration and mitochondrial ROS that reinforce the necrosome.
- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026 Front Immunol]]
  - RHIM-mediated activation by RIPK1/ZBP1/TRIF plus context-specific regulators (RSK3, CSNK1G2) and pathogen bypass (SFTSV NSs); non-MLKL substrates CaMKII, PDC, and PGAM5.
- [[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green 2014 NEJM — Necroptosis]]
  - RIPK3 as the definitional molecule of necroptosis; e10.5 lethality-rescue genetics; vaccinia-virus susceptibility of RIPK3-KO mice; glomerular-endothelial RIPK3 expression; RIPK3-linked inflammation via RIG-I/NLRP3.
- [[_document_ - FLIP the Switch Regulation of Apoptosis and Necroptosis by cFLIP|Tsuchiya et al. 2015]]
  - RIPK3 kinase dependence of cIAP-loss/MC159 necroptosis; D161N or pharmacological RIPK3 inhibition redirects the ripoptosome toward c-FLIP_L-enhanced apoptosis.
- [[_document_ - Jog Caricchio 2013 Cell Death Dis PARP-1 estradiol sex bias cell death|Jog & Caricchio 2013 Cell Death Dis]]
  - H₂O₂-induced macrophage necrosis is RIP-3-independent in both sexes, whereas it is PARP-1-dependent in males only.
- [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]]
  - Coumermycin-dimerized RIPK3-gyrase triggers MLKL-dependent necroptosis and caspase-dependent apoptosis in MEFs; QVD partitions the two and necroptosis proceeds without DRP1.

#

## Connections
- [[RIPK3]] — related entity
- [[Pyruvate Dehydrogenase]] — RIPK3 substrate (E3 Thr135); couples RIPK3 to aerobic respiration and ROS
- [[Necroptosis]] — death program driven by RIPK3-dependent necrosome assembly and metabolic amplification
- [[MLKL]] — downstream effector also required for RIPK3 access to mitochondria-localized PDC
- [[c-FLIP]] — isoform balance upstream of RIPK3: FLIP_L keeps RIPK1/RIPK3 cleaved and blocks necroptosis; FLIP_S licenses it
- [[Ripoptosome]] — platform whose persistence (failure to cleave RIPK1) hands off to RIPK3
- [[PARP1]] — alternative necrosis executor that operates independently of RIPK3 in H₂O₂-treated macrophages
- [[Bone marrow-derived macrophages]] — cell system where RIP-3 independence of H₂O₂ necrosis was shown
- [[DRP1]] — mitochondrial fission GTPase dispensable for RIPK3-dimerization-induced necroptosis
- [[Q-VD-OPh]] — pan-caspase inhibitor that separates RIPK3-induced apoptosis from RIPK3-induced necroptosis

## Linking Summary
- New links added: [[RIPK3]], [[Pyruvate Dehydrogenase]], [[Necroptosis]], [[MLKL]], [[Pyruvate]], [[MPC]], [[UK5099]], [[ROS]], [[PYGL]], [[GLUL]], [[GLUD1]]
  - Strong connections to strengthen: [[RIPK3]] ↔ [[Pyruvate Dehydrogenase]] ↔ [[Necroptosis]]
- Suggested new entity notes to create: [[PYGL]], [[GLUL]], [[GLUD1]]
- Source enrichment (2026-09-14): [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]] — context-specific RIPK3 regulators (RSK3, CSNK1G2, SFTSV NSs) and non-MLKL substrates (CaMKII, PDC, PGAM5). New links: [[RSK3]], [[CSNK1G2]], [[CaMKII]], [[PGAM5]], [[TRIF]].
- Source enrichment (2026-09-14): [[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green 2014]] — RIPK3 as the definitional kinase; e10.5 rescue genetics; vaccinia-KO lethality; glomerular-endothelial expression; non-necroptotic inflammation via RIG-I/NLRP3. New links: [[FADD]], [[c-FLIP]], [[Caspase-8]], [[Retinoic-acid-inducible protein I-like receptor]], [[NLRP3]], [[Inflammasome]], [[Endothelial Cells]].
- Source enrichment (2026-11-19): [[_document_ - FLIP the Switch Regulation of Apoptosis and Necroptosis by cFLIP|Tsuchiya et al. 2015]] — RIPK3 kinase dependence of cIAP-loss/MC159 necroptosis and the D161N/ inhibitor paradox (necroptosis blocked but apoptosis favored, enhanced by FLIP_L). New links: [[Ripoptosome]].
- Source enrichment (2026-12-08): Jog & Caricchio 2013 — H₂O₂ necrosis is RIP-3- and RIP-1-independent in both sexes; PARP-1 dependence is male-specific. New links: [[PARP1]], [[Bone marrow-derived macrophages]].
- Source enrichment (2026-12-14): [[_document_ - Necroptosis induced by RIPK3 requires MLKL but not Drp1|Moujalled et al. 2014]] — RIPK3-gyrase dimerization triggers MLKL-dependent necroptosis plus caspase-dependent apoptosis; QVD partitioning shows the necroptotic arm is independent of DRP1. New links: [[MEF]], [[Q-VD-OPh]], [[DRP1]].

