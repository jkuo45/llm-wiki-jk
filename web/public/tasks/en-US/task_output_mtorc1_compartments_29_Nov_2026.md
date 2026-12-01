---
title: Lysosomal versus Mitochondrial mTORC1 Pools — Comparative Analysis of Recruitment, Substrates, Outputs, and the Nutrient-Induced Mitochondrial Activity Route
description: Comparative synthesis of the lysosomal and mitochondrial pools of mTORC1 across recruitment logic, local substrates, downstream outputs, and evidence tier in yeast, fission yeast, Arabidopsis, and mammalian models, with mechanism-level detail on the NiMA route through SOD1 Thr40 phosphorylation, its tau and TSC gating, and its disruption by amyloid-β oligomers.
created: 2026-11-29
updated: 2026-11-29
source: src/notes/autophagy/Mitochondrial mTORC1.md; src/notes/autophagy/Nutrient-induced Mitochondrial Activity.md; src/notes/_link/mTORC1.md; src/notes/_link/Mitochondria.md; src/notes/autophagy/Mitochondria-Lysosome Crosstalk.md; src/notes/autophagy/mTORC1-Lysosome Compartment.md; src/notes/autophagy/_document_ - Mitochondria-lysosome crosstalk in health and disease.md; web sources listed in Sources
tags:
  - task-output
  - mtor-signaling
  - mitochondria
  - lysosome
  - neurodegeneration
  - evidence-synthesis
author: []
type: task-output
---

# Lysosomal versus Mitochondrial mTORC1 Pools — Comparative Analysis of Recruitment, Substrates, Outputs, and the Nutrient-Induced Mitochondrial Activity Route

Date: November 2026

## Scope and evidence tiers

This task compares the two subcellular pools of [[mTORC1]] that carry distinct biological meaning in the vault: the lysosome-anchored pool and the pool reported at mitochondria. It resolves the question of whether the mitochondrial pool drives the lysosome-to-mitochondria nutrient signal (it does not), documents the recruitment logic that separates the two, and specifies the evidence tier for each claim.

Evidence tiers follow the vault scale: Tier 1 = human randomized trial; Tier 2 = human cohort or postmortem association; Tier 3 = in-vivo animal, including non-mammalian model organisms; Tier 4 = in-vitro or ex-vivo cells; Tier 5 = hypothesis or untested.

Primary data exist in mammalian cell lines (Tier 4), in human postmortem Alzheimer brain (Tier 2), in *S. cerevisiae*, *S. pombe*, and *Arabidopsis* (Tier 3), and in *C. elegans* (Tier 3). No human interventional study separates the pools. The mammalian mitochondrial pool remains unresolved at the level of complex composition and recruitment mechanism; the lysosomal pool does not.

Vault entities created during this task: [[Mitochondrial mTORC1]] and [[Nutrient-induced Mitochondrial Activity]] (both in `src/notes/autophagy/`), with bidirectional wiring to [[mTORC1]], [[mTORC1-Lysosome Compartment]], [[Mitochondria]], [[Mitochondria-Lysosome Crosstalk]], [[SOD1]], [[Tau]], [[ATF4]], [[Mitochondrial Unfolded Protein Response]], and [[Alzheimer's Disease]].

## What the two pools are

Both pools are the same catalytic assembly — mTOR kinase with Raptor, mLST8, PRAS40, and Deptor — differing in location, recruitment, substrate access, and strength of support. The distinction is not a difference in catalytic identity but a difference in context, which is why the same drug (rapamycin) and the same subunit deletions perturb both simultaneously.

The lysosomal pool is anchored by the [[Ragulator]]–[[Rag proteins|Rag]] tethering architecture: Ragulator (LAMTOR1–5) is membrane-embedded in the lysosome, acts as a GEF for RagA/B, and presents GTP-loaded RagA/B to Raptor, with [[Rheb]]-GTP as the activation switch. Amino acids (leucine, arginine) drive this; GATOR1, GATOR2, and KICSTOR regulate it. The defining constraint is that mTORC1 is completely insensitive to amino acids in cells lacking Rag GTPases or Ragulator p18 (PMID 39163330).

The mitochondrial pool has no established mammalian recruitment mechanism. Its evidence base is a co-fractionation and co-immunoprecipitation literature plus fungal and plant genetics.

## Points of difference

| Axis | Lysosomal pool | Mitochondrial pool |
| --- | --- | --- |
| Membrane anchor | Ragulator-embedded, RagA/B-GTP to Raptor on LAMP1/LAMP2 surface | None established; Ragulator retargeted to mitochondria does not recruit mTORC1 (PMID 39163330) |
| Activation switch | Rheb-GTP at the lysosomal surface, downstream of PI3K–Akt–TSC | Angiotensin II via ACSL4 in adrenocortical cells (PMID 36256598, 36912011); no mammalian switch identified |
| Nutrient dependence | Absolute; nutrient-blind without Rag/Ragulator | Not established; no nutrient-dependent mitochondrial recruitment shown |
| Local substrates | ULK1 Ser757, TFEB Ser211, S6K1 Thr389, 4E-BP1/2/3, Lipin-1 | Bcl-xL as in-vitro substrate (PMID 20080789); no mitochondrion-resident canonical mTORC1 substrate confirmed |
| Principal outputs | Translation, growth, anabolism, autophagy suppression, lysosomal biogenesis via TFEB | Metabolic reprogramming, mitochondrial integrity, fission, Ca²⁺ homeostasis (fungal/plant); glycolytic shift on mTOR inhibition in leukemic cells |
| Direction of signaling | Lysosome → mitochondria (NiMA; mitoUPR via ATF4) | Mitochondria → mTORC1 (retrograde/TOMITO feedback) |
| Evidence tier | Tier 1–2 | Tier 3 (fungi, plants, worms); Tier 4 (mammalian cell lines); Tier 5 for a distinct mammalian complex |

### Why the pools cannot be separated by current tools

Genetic and pharmacological manipulations of mTORC1 subunits, rapamycin, and Rheb loss perturb both pools at once. Compartment-restricted reagents are the only clean separator: a genetically encoded inhibitor targeted to the lysosome inhibits canonical lysosomal mTORC1 and induces autophagy, while the same construct targeted to the nucleus inhibits nuclear mTORC1 and reveals non-canonical transcriptional outputs (PMID 42135521). No mitochondrial-targeted equivalent exists, which is the proximate reason the mammalian mitochondrial pool remains unresolved.

## The mitochondrial pool: what is supported and what is not

**Supported at Tier 4 (mammalian cell lines).** Ramanathan and Schreiber reported mTOR in a complex with the outer-membrane proteins Bcl-xL and VDAC1, with Bcl-xL as an in-vitro kinase substrate, and showed that inhibiting the FKBP12/rapamycin-sensitive mTOR subset shifted leukemic cells from OXPHOS toward glycolysis within 25 minutes (PMID 20080789). The complex was not resolved as mTORC1 versus mTORC2. In H295R adrenocortical carcinoma cells, angiotensin II drives phosphorylation of mitochondrial-fraction S6, Akt Thr308/Ser473, and Rictor, with GSK3β inactivated in mitochondria, distinct kinetics from epidermal growth factor, and a requirement for acyl-CoA synthetase 4 (PMID 36256598, PMID 36912011). Because Rictor is an mTORC2 subunit, these data are not cleanly assignable to mTORC1.

**Supported at Tier 3 (fungi, plants).** Deletion of the mTORC1 subunit Wat1 (mLST8 ortholog) in *S. pombe* produces respiratory defects, mitochondrial depolarization, reduced ATP, and fragmented mitochondria, phenocopied by the tor2-287 catalytic mutant; Wat1 and Tor2 interact with the porin Por1 (VDAC ortholog) and the ERMES component Mmm1, implicating an ER–mitochondria contact route (PMID 37717872). In *S. cerevisiae*, mitochondrial dysfunction raises TORC1 activity and shortens lifespan, growth of mitochondrial-defective mutants is largely rapamycin-resistant, and rapamycin extends lifespan under those conditions — the TORC1–mitochondria–TORC1 (TOMITO) loop (PMID 38713053). In *Arabidopsis*, RAPTOR1B localizes to cytoplasm and mitochondria, and TORC1-impaired seedlings show reduced ATP and suppressed actin dynamics (PMID 36095209).

**Not supported.** No canonical mTORC1 substrate has been shown to be phosphorylated from a mitochondrial pool in mammals. No Rag-independent activation switch has been identified at mitochondria in mammals. No study has demonstrated that the mitochondrial pool is required for a defined mammalian output, in contrast to the lysosomal pool, for which such demonstrations exist (NiMA, mitoUPR, autophagy suppression).

**Explicitly distinguished.** A mitochondrial Rheb pool exists in neurons, trafficking to the matrix through Tom20 and activating pyruvate dehydrogenase; the resulting changes in PDH phosphorylation, acetyl-CoA, and ATP are not evident with genetic or pharmacological manipulation of mTORC1 (PMID 33725483). Mitochondrial Rheb is therefore not evidence for mitochondrial mTORC1, and the two should not be conflated in protocols or notes.

**Methodological caveat (Tier 5, stated as an open question).** Mitochondrial fractionation co-purifies lysosomes, endoplasmic reticulum, and mitochondria-associated membranes, and mTOR is abundant in all three. Evidence resting on co-fractionation plus immunoblot alone is weaker than the equivalent assay for the lysosomal pool, where independent anchors (LAMP1, Ragulator, Rag nucleotide state) are available. This is an open methodological question, not a demonstrated artifact, and it is the single largest gap in the mammalian case.

## The NiMA route in detail

[[Nutrient-induced Mitochondrial Activity]] (NiMA) is the lysosome-to-mitochondria route in which insulin or amino-acid stimulation of lysosomal mTORC1 raises neuronal mitochondrial activity and governs mitochondrial DNA synthesis. Norambuena and colleagues defined it and showed that the mitochondrial mTORC1 pool is not required: the signal originates at the lysosome and reaches mitochondria without the kinase acting at the mitochondrial surface (PMID 30348864).

### Cascade

1. **Trigger.** Insulin or arginine-plus-leucine activates lysosomal mTORC1, measured by phosphorylation of a lysosome-targeted mTORC1 reporter (LysoTorcar) at Thr37/Thr46/Ser65. Basal reporter phosphorylation falls approximately 70% with the ATP-competitive inhibitor Torin 1.
2. **Effector.** mTORC1 phosphorylates human [[SOD1]] at Thr40, downregulating SOD1 activity. Nutrient stimulation lowers SOD1 activity by approximately 60% in wild-type neurons and approximately 10% in tau-knockout neurons.
3. **Nucleoid output.** Suppressed SOD1 activity reduces mtDNA replication: EdU incorporation into mtDNA falls approximately 30% in wild-type neurons after nutrient stimulation (16.35 → 11.9 foci per cell). A phospho-null Thr40Ala mutant abolishes nutrient sensitivity; the phosphomimetic Thr40Glu reproduces the nutrient-stimulated state and renders cells insensitive to further nutrient challenge.
4. **Respiratory output.** SOD1 inhibition with ATN-224 lowers the enzyme-bound NAD(P)H fraction by two-photon fluorescence lifetime imaging in HEK293 cells, mouse neurons, and live mouse cortex, and lowers oxygen consumption in neuronal culture. In vivo photoacoustic measurements show increased venous O₂ saturation with reduced oxygen extraction fraction and reduced cerebral metabolic rate of oxygen.

The route is independent of the canonical mTORC1 substrates S6K1, 4E-BP/eIF4E, and Bcl-xL, which is what placed SOD1 in the pathway.

### Gating by tau and by TSC positioning

- Tau reduces lysosomal TSC content under nutrient stimulation, raising lysosomal mTORC1 activity and suppressing SOD1 activity and mtDNA synthesis. Tau-knockout neurons carry approximately twice the replicating nucleoids (36.4 versus 16.35 foci per cell) and are insensitive to nutrient stimulation.
- Re-expressing human 2N4R tau in tau-knockout neurons restores basal nucleoid counts and nutrient sensitivity.
- Genetically raising mTORC1 activity in tau-knockout neurons by knockdown of TSC2 or NPRL3 (GATOR1) reduces replicating nucleoids by approximately 50%, matching wild-type values.
- A LysoTorcar reporter shows baseline lysosomal mTORC1 phosphorylation approximately 40% higher with tau expression, and a further 50% increase after insulin or arginine/leucine.

### Disruption

- **Alzheimer's disease (Tier 4 cells, Tier 2 human brain).** Amyloid-β oligomers stimulate mTORC1 kinase activity at the plasma membrane but not at lysosomes, and block NiMA through a tau-dependent mechanism; a parallel report frames this as Tau-dependent translocation of mTORC1 from lysosomes to the plasma membrane, where activation drives cell-cycle re-entry and neuronal death. Amyloid-β oligomers increase mtDNA synthesis approximately 30% in wild-type neurons but not in SOD1 Thr40Glu-expressing neurons, and not at all in tau-knockout neurons. SOD1 activity is approximately 40% higher in Alzheimer brain extracts than in controls (8 control, 6 Alzheimer donors).
- **Tuberous sclerosis (Tier 4).** Patient fibroblasts show mtDNA synthesis refractory to nutrient stimulation; restoring wild-type TSC1 restores basal nucleoid counts and nutrient sensitivity.

### Directionality, which matters for interpretation

Nutrient-stimulated lysosomal mTORC1 activity **raises** mitochondrial respiratory activity while **lowering** mtDNA synthesis. The two outputs move in opposite directions and are not interchangeable as readouts of "mitochondrial activation." Any protocol that infers mitochondrial activity from a single readout — nucleoid counts, oxygen consumption, or NAD(P)H fluorescence lifetime — should state which arm it is measuring.

## Parallel route: the mitochondrial unfolded protein response

The mitoUPR uses the same initiating lysosomal pool with a different effector. Lysosomes mediate the mitoUPR through mTORC1-dependent [[ATF4]] phosphorylation (PMID 37679337), and in *C. elegans* mitochondrial stress stimulates v-ATPase/Rheb-dependent TORC1 activation, which raises ATFS-1 translation (PMID 36314986). Note that the TORC1 activity in that route acts upstream of the mitochondrial response, not at the organelle.

## Cross-talk: the axis is a closed circuit

The lysosome-to-mitochondria direction (NiMA; mitoUPR) and the mitochondria-to-lysosome direction (TOMITO-type retrograde feedback, in which mitochondrial dysfunction raises TORC1 activity and shortens lifespan) together make the axis a closed regulatory circuit. Mitochondrial function is an input to TORC1 activity, not merely an output of it.

## Consequences for vault protocols

The separation has practical implications for the vault's aging and hormesis work:

- Rapamycin at doses that inhibit lysosomal mTORC1 will also hit any mitochondrial pool, so effects on mitochondrial function cannot be attributed to a specific pool with rapamycin alone.
- Interventions described as "mTORC1 inhibition" in mitochondrial disease contexts (Leigh syndrome, frataxin deficiency) act on the lysosomal pool, which is the one documented to gate mitochondrial function; the mitochondrial pool is not an alternative explanation for those benefits.
- Any intervention intended to raise mitochondrial respiration via the NiMA route must act upstream of lysosomal mTORC1, and will simultaneously reduce mtDNA synthesis. Interventions aimed at raising mtDNA synthesis (for example, in mitochondrial DNA-depletion contexts) run against this axis rather than with it.

## Open questions

1. Does a mTORC1 complex with Raptor and mLST8 assemble at mitochondria in mammals, and if so what activates it? No Rag-independent mammalian switch has been identified.
2. Which substrates are accessible only to the mitochondrial pool? None have been confirmed; the SOD1 route is lysosomal.
3. Does the mitochondrial pool matter in human disease? No human interventional study isolates it; the Tier 2 evidence (Alzheimer brain SOD1 activity) concerns the lysosomal route.
4. Can a compartment-targeted inhibitor or a mito-reporter for mTORC1 be built, as has been done for the lysosome and the nucleus (PMID 42135521)? This is the enabling tool for the whole question.
5. Do the ER–mitochondria contact route implicated by the *S. pombe* Wat1–Por1–Mmm1 interaction (PMID 37717872) operate in mammals, and is it where a mitochondrial pool would assemble?

## Sources

Vault notes: `src/notes/autophagy/Mitochondrial mTORC1.md`; `src/notes/autophagy/Nutrient-induced Mitochondrial Activity.md`; `src/notes/_link/mTORC1.md`; `src/notes/_link/Mitochondria.md`; `src/notes/_link/SOD1.md`; `src/notes/_link/Tau.md`; `src/notes/_link/ATF4.md`; `src/notes/_link/Mitochondrial Unfolded Protein Response.md`; `src/notes/_link/Alzheimer's Disease.md`; `src/notes/autophagy/Mitochondria-Lysosome Crosstalk.md`; `src/notes/autophagy/mTORC1-Lysosome Compartment.md`; `src/notes/autophagy/_document_ - Mitochondria-lysosome crosstalk in health and disease.md`.

External literature:

- PMID 20080789 — Ramanathan A, Schreiber SL. Direct control of mitochondrial function by mTOR. *PNAS* 2009.
- PMID 30348864 — Norambuena A, Wallrabe H, Cao R, et al. A novel lysosome-to-mitochondria signaling pathway disrupted by amyloid-β oligomers. *EMBO J* 2018.
- PMID 35452786 — Norambuena A, Sun X, Wallrabe H, et al. SOD1 mediates lysosome-to-mitochondria communication and its dysregulation by amyloid-β oligomers. *Neurobiol Dis* 2022.
- PMID 36256598 — Helfenberger KE, Argentino GF, Benzo Y, et al. Angiotensin II regulates mitochondrial mTOR pathway activity dependent on acyl-CoA synthetase 4 in adrenocortical cells. *Endocrinology* 2022.
- PMID 36912011 — Helfenberger KE, et al. Angiotensin II-activated mTOR pathway passes through mitochondrion in adrenocortical cells. *Endocrinology* 2023.
- PMID 39163330 — Valenstein ML, Lalgudi PV, Gu X, et al. Rag-Ragulator is the central organizer of the physical architecture of the mTORC1 nutrient-sensing pathway. *PNAS* 2024.
- PMID 37717872 — Anjum S, Srivastava S, Panigrahi L, et al. TORC1 mediated regulation of mitochondrial integrity and calcium ion homeostasis by Wat1/mLst8 in *S. pombe*. *Int J Biol Macromol* 2023.
- PMID 38713053 — Alfatah M, Lim JJJ, Zhang Y, et al. Uncharacterized yeast gene YBR238C, an effector of TORC1 signaling in a mitochondrial feedback loop. *eLife* 2024.
- PMID 36095209 — Dai L, Wang B, Wang T, et al. The TOR complex controls ATP levels to regulate actin cytoskeleton dynamics in *Arabidopsis*. *PNAS* 2022.
- PMID 33725483 — Yang W, Pang D, Chen M, et al. Rheb mediates neuronal-activity-induced mitochondrial energetics through mTORC1-independent PDH activation. *Dev Cell* 2021.
- PMID 36314986 — Li TY, Gao AW, Li X, et al. V-ATPase/TORC1-mediated ATFS-1 translation directs mitochondrial UPR activation in *C. elegans*. *J Cell Biol* 2023.
- PMID 37679337 — Li TY, Wang Q, Gao AW, et al. Lysosomes mediate the mitochondrial UPR via mTORC1-dependent ATF4 phosphorylation. *Cell Discov* 2023.
- PMID 42135521 — Genetically targeted mTORC1 inhibitor reveals transcriptional control by nuclear mTORC1. *Nat Chem Biol* 2026.
- PMID 24385483 — Betz C, Hall MN. Where is mTOR and what is it doing there? *J Cell Biol* 2013.

## Linking Summary

- New links added: [[Mitochondrial mTORC1]], [[Nutrient-induced Mitochondrial Activity]], [[mTORC1-Lysosome Compartment]], [[SOD1]], [[Tau]], [[ATF4]], [[Mitochondrial Unfolded Protein Response]], [[Mitochondrial DNA]], [[Mitochondrial Matrix]], [[TOM20]], [[Rheb]], [[Ragulator]], [[Rag proteins]], [[Angiotensin II]], [[ACSL4]], [[Rapamycin]], [[Alzheimer's Disease]], [[Amyloid Beta]], [[Oxidative Phosphorylation]]
- Strong connections to strengthen: [[mTORC1]] ↔ [[Mitochondrial mTORC1]], [[mTORC1]] ↔ [[Nutrient-induced Mitochondrial Activity]], [[SOD1]] ↔ [[Nutrient-induced Mitochondrial Activity]], [[Mitochondria-Lysosome Crosstalk]] ↔ [[Nutrient-induced Mitochondrial Activity]]
- Suggested new entity notes to create: [[LysoTorcar]], [[Tuberous sclerosis complex]], [[TOMITO]]
