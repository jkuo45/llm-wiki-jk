---
title: Nutrient-induced Mitochondrial Activity
description: NiMA is the lysosome-to-mitochondria signaling route in which insulin or amino-acid stimulation of lysosomal mTORC1 raises neuronal mitochondrial activity and sets mitochondrial DNA synthesis, downstream of mTORC1-catalyzed SOD1 Thr40 phosphorylation; it is blocked by amyloid-beta oligomers in a tau-dependent manner.
protected: false
created: 2026-11-29
updated: 2026-11-29
tags:
  - biological-process
  - mitochondria
  - lysosome
  - mtor-signaling
url: #
source: #
aliases:
  - NiMA
  - nutrient-induced mitochondrial activity
---

# Nutrient-induced Mitochondrial Activity

**Nutrient-induced mitochondrial activity (NiMA)** is the inter-organelle signaling route in which insulin or amino-acid stimulation of lysosomal [[mTORC1]] raises mitochondrial activity in neurons and governs mitochondrial DNA synthesis. It was defined by Norambuena and colleagues (PMID 30348864) as a directed lysosome-to-mitochondria pathway, and the mitochondrial pool of mTORC1 was shown to be dispensable for it — the signal originates at the lysosome and reaches mitochondria without the kinase acting at the mitochondrial surface.

## Mechanism

Evidence tiers follow the vault scale: Tier 1 = human randomized trial; Tier 2 = human cohort or postmortem association; Tier 3 = in-vivo animal, including non-mammalian model organisms; Tier 4 = in-vitro or ex-vivo cells; Tier 5 = hypothesis or untested. All quantitative values below are Tier 4 (mouse and human primary cells) except the human Alzheimer brain comparison, which is Tier 2.

The cascade links nutrient sensing, kinase activity, redox enzyme modification, and nucleoid replication in a single chain:

- **Trigger.** Insulin or an arginine-plus-leucine mixture activates lysosomal mTORC1 in neurons, measured as phosphorylation of a lysosome-targeted mTORC1 reporter (LysoTorcar) at Thr37, Thr46, and Ser65; the reporter's basal phosphorylation falls approximately 70% with the ATP-competitive inhibitor Torin 1.
- **Effector substrate.** mTORC1 phosphorylates human [[SOD1]] at Thr40, which downregulates SOD1 activity. Nutrient stimulation lowers SOD1 activity by approximately 60% in wild-type neurons but only approximately 10% in tau-knockout neurons.
- **Mitochondrial output.** Suppressed SOD1 activity reduces mitochondrial nucleoid replication: EdU incorporation into mtDNA falls about 30% in wild-type neurons after nutrient stimulation (16.35 → 11.9 foci per cell). A phospho-null SOD1 Thr40Ala mutant abolishes nutrient sensitivity of mtDNA synthesis, and the phosphomimetic Thr40Glu mutant reproduces the nutrient-stimulated state. SOD1 inhibition (ATN-224) and SOD1 knockdown reduce mtDNA replication by approximately 60% and 70% respectively.
- **Respiration.** The same axis raises oxidative capacity: inhibiting SOD1 with ATN-224 lowers the enzyme-bound NAD(P)H fraction measured by two-photon fluorescence lifetime imaging in cultured cells and in live mouse cortex, and lowers oxygen consumption in neuronal culture; in vivo photoacoustic measurements show increased venous O₂ saturation with reduced oxygen extraction fraction and reduced cerebral metabolic rate of oxygen. The direction of the ATN-224 effect on respiration is the opposite of what SOD1 inhibition alone would predict; the authors attribute it to copper sequestration inhibiting cytochrome-c oxidase rather than to SOD1 inhibition, so ATN-224 is not a clean SOD1-only probe for this output.

NiMA is independent of the canonical mTORC1 substrates S6K1, 4E-BP/eIF4E, and Bcl-xL, which is what placed SOD1 in the pathway.

## Tau and TSC Positioning

The route is gated upstream by the position of the TSC complex on the lysosome rather than by mTORC1 abundance:

- Tau reduces lysosomal TSC content under nutrient stimulation, raising lysosomal mTORC1 activity and suppressing SOD1 activity and mtDNA synthesis. Tau-knockout neurons carry approximately twice the number of replicating nucleoids (36.4 versus 16.35 foci per cell) and are insensitive to nutrient stimulation.
- Re-expressing human 2N4R tau in tau-knockout neurons restores basal nucleoid counts and nutrient sensitivity.
- Genetically raising mTORC1 activity in tau-knockout neurons by knockdown of TSC2 or NPRL3 (GATOR1) reduces replicating nucleoids by about 50%, matching wild-type values.
- A LysoTorcar reporter shows baseline lysosomal mTORC1 phosphorylation approximately 40% higher with tau expression and a further 50% increase after insulin or arginine/leucine stimulation.

## Disruption in Disease

- **Alzheimer's disease.** Amyloid-β oligomers stimulate mTORC1 kinase activity at the plasma membrane but not at lysosomes, and block NiMA through a tau-dependent mechanism; a parallel report frames this as Tau-dependent translocation of mTORC1 from lysosomes to the plasma membrane, where activation drives cell-cycle re-entry and neuronal death (Tier 4). Amyloid-β oligomers increase mtDNA synthesis by approximately 30% in wild-type neurons but not in SOD1 Thr40Glu-expressing neurons, and not at all in tau-knockout neurons. SOD1 activity is approximately 40% higher in Alzheimer brain extracts than in controls (8 control and 6 Alzheimer donors; Tier 2).
- **Tuberous sclerosis.** Fibroblasts from patients with tuberous sclerosis complex show mtDNA synthesis refractory to nutrient stimulation; restoring wild-type TSC1 restores both basal nucleoid counts and nutrient sensitivity (Tier 4).

## Directionality

Nutrient-stimulated lysosomal mTORC1 activity **raises** mitochondrial respiratory activity while **lowering** mtDNA synthesis in this route. The two outputs move in opposite directions and are not interchangeable as readouts of "mitochondrial activation." The respiration arm of the evidence carries the caveat that the pharmacological probe used (ATN-224) is a copper chelator with an independent effect on cytochrome-c oxidase.

## Documents

- [[_document_ - Mitochondria-lysosome crosstalk in health and disease]] — describes NiMA as a lysosome-to-mitochondria signaling pathway and its disruption by amyloid-β oligomers.

## Connections

- [[mTORC1]] — Lysosomal pool whose insulin/amino-acid activation initiates NiMA; the mitochondrial pool is not required.
- [[SOD1]] — Effector substrate phosphorylated by mTORC1 at Thr40; activity inversely tracks mtDNA synthesis.
- [[Mitochondrial DNA]] — Synthetic output regulated downstream of SOD1 in the NiMA cascade.
- [[Tau]] — Gates the route by controlling lysosomal TSC positioning; required for amyloid-β oligomer effects.
- [[Amyloid Beta]] — Blocks lysosomal mTORC1 activation and NiMA through a tau-dependent mechanism.
- [[Alzheimer's Disease]] — Disease context in which NiMA is disrupted and SOD1 activity is elevated.
- [[TSC1]] / [[TSC2]] — Lysosomal positioning of the TSC complex sets mTORC1 activity in this route; mutations cause nutrient-refractory mtDNA synthesis.
- [[Lysosome]] — Origin organelle of the signal and site of mTORC1 recruitment and TSC positioning.
- [[Mitochondria]] — Recipient organelle; activity and respiration rise with NiMA.
- [[Oxidative Phosphorylation]] — Respiratory output raised downstream of SOD1 inhibition.
- [[Mitochondrial mTORC1]] — Distinct pool; shown not to be the driver of NiMA.
- [[Mitochondrial Unfolded Protein Response]] — Parallel lysosome-to-mitochondria route relayed through the same lysosomal mTORC1 pool.
- [[Rapamycin]] — Pharmacological means of suppressing the initiating lysosomal mTORC1 activity.
- [[mTORC1-Lysosome Compartment]] — Signaling platform on which NiMA depends.
- [[Mitochondrial Matrix]] — Compartment in which replicating nucleoids reside.

## Linking Summary

- New links added: [[mTORC1]], [[SOD1]], [[Mitochondrial DNA]], [[Tau]], [[Amyloid Beta]], [[Alzheimer's Disease]], [[TSC1]], [[TSC2]], [[Lysosome]], [[Mitochondria]], [[Oxidative Phosphorylation]], [[Mitochondrial mTORC1]], [[Mitochondrial Unfolded Protein Response]], [[Rapamycin]], [[mTORC1-Lysosome Compartment]], [[Mitochondrial Matrix]]
- Suggested new entity notes to create: [[LysoTorcar]], [[Tuberous sclerosis complex]]
- Strong connections to strengthen: [[Nutrient-induced Mitochondrial Activity]] ↔ [[mTORC1]], [[Nutrient-induced Mitochondrial Activity]] ↔ [[SOD1]], [[Nutrient-induced Mitochondrial Activity]] ↔ [[Mitochondrial DNA]]
