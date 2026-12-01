---
title: Mitochondrial mTORC1
description: The subcellular pool of mTORC1 reported at mitochondria, distinguished from the lysosome-anchored pool by recruitment logic, local substrates, and evidence tier; well documented in yeast, fission yeast, and Arabidopsis, incompletely resolved in mammals, and shown to be dispensable for the lysosome-to-mitochondria nutrient signal.
protected: false
created: 2026-11-29
updated: 2026-11-29
tags:
  - complex
  - mtor-signaling
  - mitochondria
  - lysosome
url: #
source: #
aliases:
  - mitochondrial mTOR
  - mito-mTORC1
  - mitochondrial mTORC1 pool
---

# Mitochondrial mTORC1

**Mitochondrial mTORC1** denotes the pool of mTOR kinase activity reported at mitochondria, as distinct from the lysosome-anchored pool described in [[mTORC1-Lysosome Compartment]]. The two pools share the same catalytic subunit and the same core assembly logic (mTOR–Raptor–mLST8–PRAS40–Deptor); what differs is where the complex sits, how it is recruited, which substrates it can reach, and how well each pool is supported by primary data.

## Evidence Basis

The existence of a mitochondrial mTOR pool rests on evidence of uneven quality, and the mammalian literature is weaker than the fungal and plant literature. Evidence tiers follow the vault scale: Tier 1 = human randomized trial; Tier 2 = human cohort or postmortem association; Tier 3 = in-vivo animal, including non-mammalian model organisms; Tier 4 = in-vitro or ex-vivo cells; Tier 5 = hypothesis or untested.

- **Mammalian, cell-line tier (Tier 4).** Ramanathan and Schreiber reported mTOR in a complex with the outer-membrane proteins Bcl-xL and VDAC1, with Bcl-xL as an in-vitro kinase substrate, and showed that inhibiting the FKBP12/rapamycin-sensitive mTOR subset shifted leukemic cells from OXPHOS toward glycolysis within 25 minutes (PMID 20080789). The complex was not resolved as mTORC1 versus mTORC2, and no Raptor-dependent recruitment mechanism was identified.
- **Mammalian, adrenocortical model (Tier 4).** In H295R human adrenocortical carcinoma cells, angiotensin II drives phosphorylation of mTORC1/2 pathway proteins in the mitochondrial fraction: ribosomal protein S6, Akt Thr308 and Ser473, Rictor, and inactivation of GSK3β, with distinct activation kinetics from epidermal growth factor and with acyl-CoA synthetase 4 required for the effect (PMID 36256598, PMID 36912011). Rictor is an mTORC2 subunit, so the mitochondrial pool in these experiments is not cleanly assigned to mTORC1.
- **Fission yeast, genetic tier (Tier 3).** Loss of the mTORC1 subunit Wat1 (mLST8 ortholog) in *Schizosaccharomyces pombe* causes respiratory defects, mitochondrial depolarization, reduced ATP production, and fragmented mitochondria, and the same phenotype appears in the tor2-287 catalytic mutant; Wat1 and Tor2 interact with the porin Por1 (VDAC ortholog) and the ERMES component Mmm1, implicating a mitochondria–ER contact route (PMID 37717872).
- **Budding yeast, feedback tier (Tier 3).** In *Saccharomyces cerevisiae*, mitochondrial dysfunction raises TORC1 activity and accelerates aging, and the growth of mitochondrial-defective mutants is largely rapamycin-resistant while rapamycin extends lifespan under those conditions — the TORC1–mitochondria–TORC1 (TOMITO) loop (PMID 38713053).
- **Arabidopsis, genetic tier (Tier 3).** RAPTOR1B localizes to both cytoplasm and mitochondria, and TORC1-impaired seedlings show reduced ATP levels and suppressed actin dynamics (PMID 36095209).
- **Mammalian, negative constraint on recruitment (Tier 4).** Retargeting Ragulator to the mitochondrial surface relocalizes the Rag GTPases and the GATOR complexes to mitochondria but does **not** enable nutrient-regulated recruitment of mTORC1 to mitochondria, and mTORC1 is completely amino-acid-insensitive in cells lacking Rag GTPases or Ragulator p18 (PMID 39163330). This places a firm boundary on any claim that a canonical, Rag-dependent mTORC1 assembles at mitochondria.
- **Mammalian, compartment-targeted tool (Tier 4).** Genetically encoded mTORC1 inhibitors restricted to the lysosome or the nucleus produce distinct outputs from the same enzyme pool, establishing that spatial compartmentalization of mTORC1 is experimentally tractable (PMID 42135521). No equivalent mitochondrial-targeted reagent exists, which is the main reason the mammalian mitochondrial pool remains unresolved.

### Mitochondrial Rheb is not the same as mitochondrial mTORC1

Mitochondrially localized Rheb has been reported in neurons, where it traffics to the matrix through Tom20 and activates pyruvate dehydrogenase; the resulting changes in PDH phosphorylation, acetyl-CoA, and ATP are **not** evident with genetic or pharmacological manipulation of mTORC1 (PMID 33725483). A mitochondrial Rheb pool therefore exists and acts, but it is not evidence for a mitochondrial mTORC1 pool, and the two should not be conflated. Separately, mitochondrial stress activates v-ATPase/Rheb-dependent TORC1 to raise ATFS-1 translation in *C. elegans* (PMID 36314986), which places the TORC1 activity in that route upstream of the mitochondrial response rather than at the organelle.

## Points of Difference from the Lysosomal Pool

| Axis | Lysosomal pool | Mitochondrial pool |
| --- | --- | --- |
| Membrane anchor | [[Ragulator]]–[[Rag proteins\|Rag]] tethering to LAMP1/LAMP2 lysosomal surface | No demonstrated Rag-dependent anchor; Ragulator retargeting fails to recruit mTORC1 |
| Activation switch | [[Rheb]]-GTP at the lysosomal surface, fed by PI3K–Akt–TSC | Angiotensin II/ACSL4 route in adrenocortical cells; no demonstrated mammalian switch; mitochondrial [[Rheb]] acts independently of mTORC1 |
| Nutrient sensitivity | Absolute requirement; Rag/Ragulator-independent cells are nutrient-blind | Not established; no nutrient-dependent mitochondrial recruitment demonstrated |
| Local substrates | ULK1, TFEB, S6K1, 4E-BP1, Lipin-1 | Bcl-xL (in vitro); [[SOD1]] in the lysosomal route; no mitochondrion-resident canonical mTORC1 substrate confirmed |
| Principal output | Growth, translation, autophagy suppression, lysosomal biogenesis | Metabolic reprogramming, mitochondrial integrity, fission, Ca²⁺ homeostasis (fungal and plant data) |
| Direction of organelle signaling | Lysosome → mitochondria (NiMA, mitoUPR) | Mitochondria → mTORC1 (retrograde/TOMITO) |
| Evidence tier | Tier 1–2, reproducible | Tier 3 in fungi and plants; Tier 4 in mammalian cell lines; Tier 5 for a distinct mammalian complex |

## Methodological Caveat

Mitochondrial fractionation co-purifies lysosomes, endoplasmic reticulum, and mitochondria-associated membranes, and mTOR is abundant in all three. Evidence for a mitochondrial mTOR pool that rests on co-fractionation plus immunoblot alone is therefore weaker than the same assay performed for the lysosomal pool, where independent localization anchors (LAMP1, Ragulator, Rag nucleotide state) are available. This concern is stated as an open methodological question, not as a demonstrated artifact.

## Relationship to the Lysosomal Pool

The two pools are not independent modules. Mitochondrial state feeds back onto the lysosomal pool through nutrient and redox sensing, and the lysosomal pool signals outward to mitochondria through the pathways catalogued under [[Nutrient-induced Mitochondrial Activity]] and [[Mitochondrial Unfolded Protein Response]]. Deletion of mTORC1 subunits, rapamycin treatment, and [[Rheb]] loss all perturb both compartments at once, so most genetic experiments do not separate them.

The clean separation tool developed recently is compartment-restricted inhibition: genetically encoded mTORC1 inhibitors targeted to the lysosome or the nucleus produce distinct outputs from the same pool of enzyme, demonstrating that mTORC1 activity is spatially compartmentalized (PMID 42135521). An equivalent mitochondrial-targeted reagent does not yet exist.

## Documents

- [[_document_ - Mitochondria-lysosome crosstalk in health and disease]] — distinguishes lysosomal from mitochondrial mTORC1 in nutrient-induced mitochondrial activity and in the mitochondrial unfolded protein response.

## Connections

- [[mTORC1]] — Parent complex; the lysosomal pool is the canonical, mechanistically resolved one.
- [[mTORC1-Lysosome Compartment]] — The lysosomal signaling platform that contrasts with this pool.
- [[Nutrient-induced Mitochondrial Activity]] — Lysosome-to-mitochondria signal driven by the lysosomal pool, not by mitochondrial mTORC1.
- [[Mitochondrial Unfolded Protein Response]] — MitoUPR induction relayed through lysosomal mTORC1 via ATF4 phosphorylation.
- [[Rheb]] — Activator of mTORC1 at the lysosome; a mitochondrial matrix pool has been reported in neurons but acts independently of mTORC1
- [[Ragulator]] — Lysosomal scaffold; retargeting to mitochondria fails to recruit mTORC1.
- [[Rag proteins]] — Required for nutrient-dependent recruitment at the lysosome; no mitochondrial equivalent demonstrated.
- [[Angiotensin II]] — Activates mitochondrial mTORC1/2 signaling proteins in adrenocortical cells via ACSL4.
- [[ACSL4]] — Lipid-activating enzyme required for the angiotensin II-driven mitochondrial mTOR response.
- [[Mitochondria]] — Organelle carrying the pool; also the source of retrograde input into TORC1.
- [[Lysosome]] — Organelle anchoring the canonical pool and the origin of the outward signal.
- [[Mitochondrial DNA]] — Synthetic output of the lysosomal pool; synthesis is regulated in the opposite direction by nutrient-stimulated lysosomal mTORC1.
- [[SOD1]] — Effector substrate of lysosomal mTORC1 in the nutrient-induced mitochondrial activity pathway.
- [[Rapamycin]] — Allosteric mTORC1 inhibitor; acute selectivity for FRB-bound mTORC1 does not discriminate pools.
- [[Mitophagy]] — Process whose induction depends on the lysosomal pool, not on the mitochondrial one.
- [[Aging]] — TOMITO-type feedback links mitochondrial dysfunction to TORC1 activity and lifespan.
- [[Mitochondrial Matrix]] — Compartment in which mitochondrially trafficked Rheb has been detected
- [[TOM20]] — Receptor used by mitochondrial Rheb for matrix trafficking

## Linking Summary

- New links added: [[mTORC1]], [[mTORC1-Lysosome Compartment]], [[Nutrient-induced Mitochondrial Activity]], [[Mitochondrial Unfolded Protein Response]], [[Rheb]], [[Ragulator]], [[Rag proteins]], [[Angiotensin II]], [[ACSL4]], [[Mitochondria]], [[Lysosome]], [[Mitochondrial DNA]], [[SOD1]], [[Rapamycin]], [[Mitophagy]], [[Aging]], [[Mitochondrial Matrix]], [[TOM20]]
- Suggested new entity notes to create: [[TOMITO]], [[Mitochondria-Associated Membranes]]
- Strong connections to strengthen: [[Mitochondrial mTORC1]] ↔ [[mTORC1]], [[Mitochondrial mTORC1]] ↔ [[mTORC1-Lysosome Compartment]], [[Mitochondrial mTORC1]] ↔ [[Nutrient-induced Mitochondrial Activity]]
