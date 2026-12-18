---
title: Full prodrug design — resveratrol and the resveratrol-related polyphenol STACs
description: Structural prodrug designs for resveratrol, piceatannol, butein, isoliquiritigenin, fisetin and quercetin, with conjugation-site and pharmacophore maps, candidate structures (mask set, promoieties, release trigger), synthesis route classes, comparative decision matrix, gating cascade and explicit no-go designs. Companion to the feasibility assessment of 17 Dec 2026.
created: 2026-12-17
updated: 2026-12-17
source: vault notes + medicinal chemistry design
tags: [design, pharmacology, prodrug, medicinal-chemistry, resveratrol, sirtuins, bioavailability]
author: []
---

# Full prodrug design — resveratrol and the related polyphenol STACs

Compiled 17_Dec_2026 09:20 AM PST. Companion to [[task_output_resveratrol_prodrug_bioavailability_17_Dec_2026]].

Design objective: increase systemic exposure of the **parent aglycone** after oral administration of [[Resveratrol]] and the five congeners ([[Piceatannol]], [[Butein]], [[Isoliquiritigenin]], [[Fisetin]], [[Quercetin]]) by masking the phenolic hydroxyls that drive presystemic phase II conjugation, while releasing the parent before it reaches the target.

Carried over from the feasibility assessment: the exposure gap is ~500–10,000-fold against the 10–200 µM in vitro window, no prodrug closes that, and the target itself is unsettled ([[Sirtuin Fluorimetric Activity]], [[STACs]]). This document is the chemistry design only; it does not re-argue the target question. **Design work proceeds past Gate 0 (below) only if the engagement assay is positive.**

## Design inputs

### Conjugation-site map

Resveratrol is a 3,5,4′-trihydroxystilbene. The three oxygens are not equivalent (vault: [[Resveratrol]], Tier 2/4):

| Position | Environment | Human conjugation behaviour | Mask? |
| --- | --- | --- | --- |
| 4′-OH | para to the ethene bridge; most acidic and most nucleophilic (quinone-methide resonance) | Major site — resveratrol-4′-O-glucuronide and 4′-O-sulfate are among the dominant circulating metabolites | Yes, but only with a reliably labile promoiety — it is also the key SIRT1 pharmacophore |
| 3-OH | resorcinol ring, meta to bridge | Major site — resveratrol-3-O-glucuronide is the other dominant metabolite | Yes |
| 5-OH | resorcinol ring, sterically flanked | Minor conjugation site; contributes little to conjugation flux | Optional — leaving it free lowers MW and preserves one H-bond donor |

Consequence: a **two-site mask at 3 and 4′** captures almost all of the conjugation protection with the fewest promoiety mass units. Full tri-masking (3,5,4′) is the simplest synthesis and the most lipophilic; di-masking is the more deliberate design.

### Pharmacophore map (structure–activity, residue level)

From the series SAR in the vault ([[Allosteric Activator]], [[Resveratrol]], [[Pterostilbene]]; Tier 4/5):

- **4′-OH is the key activation handle** for SIRT1 in the stilbene series. Masking it removes activity until cleaved; this makes the 4′-promoiety the most lability-critical bond in the molecule.
- **3,5-OH are tolerant to methylation** — [[Pterostilbene]] (3,5-dimethoxy) retains SIRT1 and [[AMPK]] activity. So masking 3-OH and 5-OH is pharmacophore-safe; masking 4′-OH is not, until release.
- **3′-OH (giving [[Piceatannol]]) increases potency** relative to resveratrol in several assays.
- **Chalcones:** the α,β-unsaturated ketone is a Michael acceptor and plausibly part of the Nrf2/Keap1-reactive pharmacophore; masking or saturating it abolishes that mechanism. The 2′-OH is internally H-bonded to the carbonyl and is both less reactive and less conjugated than the 4-OH.
- **Flavonols (fisetin, quercetin):** the 3-OH/4-carbonyl/5-OH chelation motif drives metal chelation and radical scavenging; the 3′,4′-catechol drives [[COMT]] turnover (fisetin → [[Geraldol]]) and much of the kinase-facing signalling. Masking 3-OH changes the mechanism, not just the PK.

### Trigger options

| Trigger | Enzyme / condition | Where | Release speed | Use |
| --- | --- | --- | --- | --- |
| Carboxylesterase | CES1/CES2, plasma and tissue esterases | Enterocyte, liver, plasma | Fast (acetate) to moderate (carbonate) | Default for phenolic esters |
| Peptidase/esterase after transport | [[PEPT1]] uptake, then intracellular hydrolysis | Small intestine | Fast | Amino-acid ester prodrugs (valacyclovir pattern) |
| Phosphatase | [[Alkaline Phosphatase]] (brush-border, liver, bone, plasma) | Lumen and tissue | Moderate, pH-dependent | Solubilising salt forms |
| Glycosidase | Lactase-phlorizin hydrolase (brush border), microbial β-glucosidase | Gut lumen / colon | Slow, variable | Natural glycosides |
| Sulfatase | [[Steroid Sulfatase]] (STS) | Liver, breast, prostate, brain, skin | Slow, tissue-limited | Tissue-depot design (hypothesis) |
| β-Glucuronidase | Lysosomal / tumour-associated | Lysosome, tumour microenvironment | Slow | Targeted delivery, not oral PK |
| Redox | Intracellular glutathione | Cytosol | Fast | Only with a self-immolative linker — not for oral |

## Design principles

1. **Mask sites, not the pharmacophore.** Every promoiety must sit on a hydroxyl that is a conjugation handle; the 4′-OH is the exception that proves the rule — it must be masked and must cleave first.
2. **Match the release compartment to the absorption window.** A prodrug hydrolysed in the lumen regenerates parent in the compartment where conjugation is most efficient. The design target is: intact across the brush border → cleaved in the enterocyte basolateral compartment or in the target tissue.
3. **Lability ladder.** Acetate > carbonate > carbamate ≈ amide > phosphate (enzyme-gated) > glycoside (enzyme-gated) > alkyl ether (effectively permanent — not a prodrug). Choose the slowest trigger that still gives complete release in the target compartment.
4. **Solubility–permeability inversion.** Acyl masking raises logP (helps permeability, hurts solubility). Phosphate and amino-acid salts invert this and are the only designs that are simultaneously more soluble and more permeable than the parent.
5. **No self-immolative linkers for oral use.** The marginal PK gain does not pay for the added complexity or the new reactive intermediates. Keep self-immolative chemistry for β-glucuronidase-targeted delivery only.
6. **Trans-stilbene geometry is a stability specification.** Light, acid and heat isomerise resveratrol and its esters to the cis form; all candidates need a specified trans content and an isomerisation limit.

## Candidate designs — resveratrol

### R1 · 3,5,4′-Tri-O-acetate (AC-RSV, resveratrol triacetate)

- **Mask set:** all three hydroxyls, as acetates.
- **Trigger:** carboxylesterase (CES1/CES2); plasma and mucosal esterases.
- **Expected effect:** low single-digit fold increase in parent exposure; may reduce first-pass conjugation but releases parent in the gut wall.
- **Precedent:** reported in the cosmetic and rodent literature; no human PK identified in the vault (unverified).
- **Synthesis:** acetic anhydride/base, clean tri-acylation.
- **Weakness:** acetate is the most labile trigger; plasma/mucosal hydrolysis before absorption is the main failure mode; logP rises into the range that needs a lipid formulation.
- **Verdict:** cheapest concept validation, not a lead.

### R2 · 3,4′-Di-O-acetate (5-OH free)

- **Mask set:** 3 and 4′.
- **Trigger:** carboxylesterase.
- **Rationale:** leaves 5-OH (minor conjugation site) free — one fewer promoiety, lower MW, better aqueous behaviour, one retained H-bond donor.
- **Synthesis:** regioselective enzymatic acylation at 4′-OH (CAL-B lipase gives 4′-O-acyl resveratrol), then 3-O-acylation with 5-O protected (silyl) or via a one-pot controlled partial acylation.
- **Verdict:** the cleaner acetate variant; use this instead of R1.

### R3 · 3,4′-O-Bis(carbonate), e.g. ethyl or isopropyl carbonate

- **Mask set:** 3 and 4′, as organic carbonates.
- **Trigger:** carboxylesterase — slower than acetate.
- **Rationale:** carbonate is more stable in gastric and intestinal fluid than acetate, so more intact prodrug reaches the enterocyte and the release happens during/after absorption rather than in the lumen. Hydrolysis releases the parent plus a benign alcohol (ethanol or isopropanol) and CO₂.
- **Synthesis:** chloroformate or dialkyl pyrocarbonate coupling, or carbonyldiimidazole + the corresponding alcohol; regioselective control as in R2.
- **Verdict:** the lead acyl-type candidate if stability data show the acetate cleaves too early.

### R4 · 3,4′-O-Bis(amino-acid ester) — L-valyl or L-isoleucyl, as a salt

- **Mask set:** 3 and 4′, as amino-acid esters; isolated as hydrochloride or mesylate salts.
- **Trigger:** proton-coupled [[PEPT1]] transport across the brush border, then intracellular peptidase and esterase hydrolysis.
- **Rationale:** this is the only design that actively increases uptake rather than only reducing metabolism. The protonated amine makes the compound water-soluble (no lipid vehicle needed); the zwitterionic form is the PEPT1 substrate. Precedent: the valacyclovir class of amino-acid ester prodrugs; amino-acid ester prodrugs of flavonoids have been reported (unverified for resveratrol specifically).
- **Synthesis:** N-Boc-protected amino acid coupled with an isobutyl chloroformate/DCC-type reagent, deprotection, salt formation.
- **Risks:** PEPT1 affinity for a bulky stilbene is uncertain (the transporter prefers a smaller peptide-like shape); ester lability in the lumen; both sites masked increases the chance of premature cleavage. Gate-2 Caco-2 permeability is the decisive experiment.
- **Verdict:** highest-ceiling oral design; take it to the first-pass screen alongside R3.

### R5 · 3,4′-O-Bis(phosphate) or 4′-O-phosphate, as Na/Mg salt

- **Mask set:** 3 and 4′, as phosphate monoesters.
- **Trigger:** [[Alkaline Phosphatase]] — brush border, liver, bone, vasculature.
- **Rationale:** ionisable at physiological pH, so aqueous solubility rises by orders of magnitude; this is the design for intravenous administration or for a soluble oral form. Precedent: fospropofol, estramustine phosphate, fosamprenavir. Reported preclinical for resveratrol (unverified numbers).
- **Risk:** brush-border ALP will dephosphorylate in the lumen. That converts the design into a slow-release oral reservoir and the released parent still meets enterocyte transferases. **Best position: parenteral or as a tumour-tissue-targeted form where tissue ALP is the trigger.**
- **Verdict:** keep for the IV/targeted branch; not the first oral lead.

### R6 · 3-O-β-D-Glucoside ([[Piceid]]) and 4′-O-β-D-glucoside

- **Trigger:** brush-border lactase-phlorizin hydrolase and/or microbial β-glucosidase in the colon.
- **Rationale:** the natural storage form in *Polygonum cuspidatum*; a genuine prodrug. But the glycoside is bulky and poorly permeant, so most release happens in the distal gut → slow release, incomplete absorption, colonic delivery rather than systemic exposure.
- **Verdict:** useful as a gut-compartment comparator and as the starting point for the quercetin design; not a systemic-exposure lead for resveratrol.

### R7 · 4′-O-Fatty acyl ester (oleoyl, linoleoyl, decanoyl)

- **Mask set:** 4′-OH; 3/5-OH optionally left free or acetylated.
- **Trigger:** tissue esterases after lymphatic distribution.
- **Rationale:** if logP is pushed above ~5 the prodrug partitions into mixed micelles and enterocyte chylomicrons and is transported via the mesenteric lymph rather than the portal vein — bypassing first-pass hepatic extraction and, if it stays esterified through the enterocyte, most enterocyte conjugation. This is the only design that changes the anatomical route. Precedent: polyphenol fatty-acid esters reported in vitro (unverified in vivo).
- **Risks:** needs a lipid-based formulation and may simply fail to be absorbed (too insoluble); the ester must not be hydrolysed by pancreatic lipase in the lumen; chronic lipid load is a tolerability factor.
- **Verdict:** high-risk, highest reward; only after R3/R4 fail to clear the Gate-3 threshold.

### R8 · Sulfate-reverse prodrug — resveratrol-3-O-sulfate (or 4′-O-sulfate)

- **Mask set:** one hydroxyl, as the sulfate ester (sodium or potassium salt).
- **Trigger:** tissue [[Steroid Sulfatase]].
- **Rationale:** this is an inversion of the usual design logic. Resveratrol sulfate is already the major circulating metabolite (Tier 2, vault: [[Resveratrol]]), so the sulphate is absorbed and distributed by the same route as the parent conjugate. If STS cleaves aryl sulfates (it does for estrone sulfate; whether it does for resveratrol sulfate is untested), the sulphate becomes a tissue-depot prodrug that releases parent preferentially in STS-rich tissue — liver, breast, prostate, brain, skin. That is a soft tissue-selective exposure claim no other candidate offers.
- **Status:** **Tier 5, hypothesis.** The whole design rests on one untested enzyme-substrate assumption; test STS hydrolysis in cell homogenate before any synthesis scale-up.
- **Synthesis:** sulfating agent (sulfur trioxide–pyridine complex or chlorosulfonic acid) with a protecting-group scheme to distinguish 3-O from 4′-O; salt formation and lyophilisation.
- **Verdict:** the highest-originality probe; run the STS experiment first, in parallel with Gate 0.

### Designs considered and rejected for this objective

| Design | Why rejected |
| --- | --- |
| Alkyl ethers (methyl, benzyl) | Not hydrolysable — permanent analogues, i.e. a different drug (that is the [[Pterostilbene]] route, not a prodrug) |
| Resveratrol-4′-O-β-D-glucuronide | β-Glucuronidase-triggered — appropriate for tumour/lysosomal targeting, the opposite of what oral exposure needs |
| Glutathione-triggered disulfide / self-immolative carbonate | Requires an added linker and a reactive intermediate; cost > gain for a single-molecule oral target |
| Nitrate-ester hybrids | Instability and handling hazards; compounds the synthesis risk for a cardiovascular mechanism already served by the parent |
| Acetate/ester mutual prodrug with a UGT inhibitor ([[Quercetin]], [[Piperine]]) | A co-administration interaction, not a prodrug; non-selective and applies to co-administered drugs too |

## Candidate designs — the five congeners

### Piceatannol

The 3′,4′-catechol adds a fourth conjugation site and a [[COMT]] O-methylation pathway (to rhapontigenin/isorhapontigenin). Two productive masks:

- **P1 · 3′,4′-O-Isopropylidene ketal (acetonide)** plus 3,4′-O-diacetate. The acetonide blocks both COMT methylation and catechol glucuronidation in one promoiety and hydrolyses in aqueous acid/esterase environments. This is the cleanest way to protect a catechol without touching the stilbene core.
- **P2 · 3′-O-β-D-Glucoside.** Natural in passion fruit; glycosidase-triggered, slow release.

Note: resveratrol dosing itself delivers piceatannol via CYP1B1 hydroxylation (unverified in the vault; CYP1B1 note missing). Measure whether P1/P2 adds exposure over what the parent already feeds.

### Butein and Isoliquiritigenin (chalcones)

The enone is the governing liability. Design rule: **do not mask the α,β-unsaturated ketone.** Protect the hydroxyls, leave the warhead alone, and accept the short effective half-life as a property of the class.

- **B1 · 3,4-O-Isopropylidene-butein.** Acetonide of the catechol B-ring; the A-ring 2′-OH is already internally H-bonded to the carbonyl and the 4′-OH can be left free or acetylated. Reduces catechol methylation and glucuronidation without touching the enone.
- **B2 · 4′-O-Acetate-butein.** Simplest; leaves the catechol free. Modest.
- **L1 · Isoliquiritin (isoliquiritigenin-4-O-β-D-glucoside) and neoisoliquiritin (4′-O-glucoside).** Natural chalcone glycosides; glycosidase-triggered; already available as reference compounds.
- **L2 · 4-O-Phosphate isoliquiritigenin.** Soluble salt, phosphatase-triggered.
- **Rejected:** reversible thiol adducts of the enone. The adduct releases on dilution and reacts with endogenous glutathione, so the release rate is uncontrolled — not a prodrug, a mixture.

### Fisetin

Conjugation sits mainly at 3-OH and 7-OH (glucuronidation) and at the 3′,4′-catechol (sulfation and COMT → [[Geraldol]]). Fisetin is also the best-characterised delivery case in the series (44.1% oral bioavailability, ~0.8 µM peak, nanocarrier AUC gains; Tier 2/3, vault: [[Fisetin]]).

- **F1 · 3,7-Di-O-acetate.** Masks the two main glucuronidation sites; leaves the catechol and 5-OH. Esterase-triggered. Cheapest design in the whole series.
- **F2 · 3,7-Di-O-phosphate (or 3-O-phosphate), salt form.** Soluble; ALP-triggered. The 3-O-phosphate leaves the 7-OH conjugation site exposed, so the di-phosphate is the more complete mask.
- **F3 · 7-O-β-D-Glucoside.** Leaves the 3-OH flavonol free (retains chelation chemistry); glycosidase-triggered; a compromise design when the 3-OH mechanism matters.
- **F4 · 3′,4′-O-Isopropylidene ketal (catechol lock).** Blocks COMT conversion to geraldol. **Caution:** geraldol is itself an active metabolite (Tier 4, vault: [[Geraldol]]), so this design reduces, rather than enhances, the active-species pool. Keep it as a mechanistic probe, not a lead.
- **F5 · 3-O-Sulfate (STS-triggered)**, the fisetin analogue of R8. Same Tier 5 status.

### Quercetin

Quercetin already has the strongest human absorption evidence in the series, and the evidence points at **glycosides**, not esters. Quercetin-4′-O-glucoside (spiraeoside) and quercetin-3-O-glucoside (isoquercitrin) are reported to be absorbed better than the aglycone in humans, using the brush-border lactase-phlorizin hydrolase and SGLT1 route (Hollman et al., 1997 — reported; PMID unverified here). This is the one congener where a "prodrug" already exists in the food supply.

- **Q1 · Isoquercitrin (3-O-β-D-glucoside).** Masks 3-OH; glycosidase-triggered; human data exist.
- **Q2 · Spiraeoside (4′-O-β-D-glucoside).** The best-absorbed natural quercetin form in the human onion studies (reported); lead for quercetin.
- **Q3 · Quercetin-3-O-phosphate, salt.** Soluble, ALP-triggered; plausible for parenteral use.
- **Q4 · Rutin (3-O-rutinoside).** Poorly absorbed; requires microbial rhamnosidase in the colon. Rejected as a systemic-exposure design; useful only as a colonic-delivery reference.
- **Q5 · Quercetin pentaacetate.** Reported antiproliferative in cancer models; not an oral-bioavailability design; lipophilic and mostly not absorbed as such. Not a lead.
- **Caution:** 3-O-glycosylation removes the flavonol chelation motif and 5-OH/4-carbonyl chemistry, so if metal chelation or direct radical scavenging is doing the work, Q1/Q3 reduce it. Q2 preserves 3-OH.

## Comparative decision matrix

Scored 1 (weak) to 5 (strong). Qualitative; no candidate has human PK data.

| Candidate | Sites masked | Trigger control | Expected oral parent-AUC gain | Developability (solubility, stability, salt form) | Synthesis accessibility | Precedent | Total / 30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R3 bis-carbonate | 3, 4′ | Carboxylesterase | 4 | 4 | 4 | 3 | 22 |
| R4 bis-valyl/isoleucyl ester | 3, 4′ | PEPT1 + esterase | 5 | 5 | 3 | 4 | 24 |
| R2 diacetate | 3, 4′ | Esterase (fast) | 3 | 3 | 5 | 4 | 21 |
| R7 4′-fatty ester | 4′ | Tissue esterase / lymphatic | 4 | 2 | 3 | 2 | 15 |
| R8 sulfate (STS depot) | 4′ or 3 | Steroid sulfatase | 4 (tissue-selective) | 4 | 3 | 1 | 16 |
| R5 bis-phosphate | 3, 4′ | ALP | 3 | 5 | 4 | 3 | 20 |
| R6 piceid | 3 | Brush-border / microbial glucosidase | 2 | 4 | 5 (natural) | 5 | 21 |
| P1 piceatannol acetonide | catechol + 3,4′ | Acid/esterase | 3 | 3 | 3 | 2 | 15 |
| F1 fisetin diacetate | 3, 7 | Esterase | 3 | 3 | 5 | 3 | 19 |
| F2 fisetin diphosphate | 3, 7 | ALP | 3 | 5 | 4 | 3 | 20 |
| F3 fisetin 7-glucoside | 7 | Glucosidase | 3 | 4 | 3 | 3 | 18 |
| Q2 spiraeoside | 4′ | Glucosidase/LPH | 4 | 5 | 3 | 5 | 23 |
| Q1 isoquercitrin | 3 | Glucosidase/LPH | 3 | 5 | 3 | 5 | 21 |
| B1 butein acetonide | catechol | Acid/esterase | 2 | 3 | 3 | 1 | 12 |
| L1 isoliquiritin | 4 | Glucosidase | 2 | 4 | 4 | 3 | 16 |

**Southern analysis of the ranking:** the top of the table is dominated by candidates that combine a known trigger with a salt-forming promoiety (R4, Q2, R3). The bottom is dominated by chalcones and by designs that rely on a single enzyme assumption (R8, B1). That is the shape the data demand: **the oral lead should come from R4 or R3, with Q2 as the congener benchmark and R8 as a separate tissue-selective probe.** R7 is the second wave, taken only if the first wave misses the Gate-3 threshold.

## Synthesis route classes

- **Regioselectivity.** 4′-OH is the most nucleophilic and most acidic hydroxyl (para-quinone methide resonance), so it reacts first. Two workable routes give the 3,4′-differential mask: (i) lipase-catalysed acylation (CAL-B gives 4′-O-acyl resveratrol cleanly), then acylation of 3-OH with 5-O protected; (ii) temporary silyl protection of 5-OH (bulky silyl ether discriminates the flanked 5-OH), then functionalisation of 3 and 4′.
- **Acyl-type (R1–R4).** Acid chloride or anhydride for the acetate; N,N′-carbonyldiimidazole plus the corresponding alcohol for the carbonate; carbodiimide/chloroformate coupling with N-protected amino acid then deprotection and salt formation for R4.
- **Phosphate (R5, F2).** Phosphoryl chloride or a protected phosphoramidite route with a regioselective mono-protection strategy, then deprotection and sodium/magnesium salt formation.
- **Sulfate (R8, F5).** Sulfur trioxide–pyridine complex or chlorosulfonic acid on a selectively protected intermediate, then salt precipitation.
- **Glycoside (R6, Q1, Q2, L1).** Koenigs–Knorr or Schmidt glycosylation with a glycosyl donor, or enzymatic glycosylation with a glycosyltransferase; direct isolation from the natural source for piceid, isoquercitrin, spiraeoside and isoliquiritin is cheaper than synthesis and gives a reference standard.
- **Acetonide (P1, B1, F4).** Acetone/2,2-dimethoxypropane with acid catalysis on the catechol.
- **Quality specifications.** Fixed trans content (light- and acid-protected handling; cis-isomer limit); residual promoiety acids and alcohol limits; no new heavy-metal catalysts; the sulfate and phosphate salts need lyophilisation and water-content control.

## Gating cascade

Each gate is a single runnable experiment with a quantitative pass criterion. Stop the candidate at the first failure. Gate 0 comes first and is not optional.

**Gate 0 — target engagement at achievable exposure.** Recombinant human SIRT1, unmodified acetylated peptide substrate, parent compound at 1, 3, 10 µM, with the E230K allosteric-dead mutant as the negative control. This is the substrate-dependence question raised by Borra et al. (2005; PMID 15749705) and Pacholec et al. (2010; PMID 20302294) and partly resolved by Hubbard et al. (2013; Science 339:1216, PMID 23430654 — verify). **Pass: any reproducible, E230K-sensitive deacetylation change at ≤10 µM.** Fail → the prodrug programme does not start.

**Gate 1 — chemical and plasma stability.** Simulated gastric fluid pH 1.2, simulated intestinal fluid pH 6.8, human plasma at 37 °C. **Pass:** <10% hydrolysis at 1 h in gastric medium; ≥30 min plasma half-life for the intact prodrug; parent is the principal product in all three.

**Gate 2 — permeability and first-pass.** Caco-2 transport (apical-to-basolateral, plus efflux ratio) and human enterocyte/hepatocyte S9 metabolism, prodrug versus parent, with a conjugate panel. **Pass:** apparent permeability at least 2-fold above parent, intact prodrug detectable on the basolateral side, and lower conjugate flux than the parent at equimolar dosing.

**Gate 3 — rodent PK with portal sampling.** Oral versus intravenous, portal and systemic plasma, LC-MS/MS for prodrug, parent, glucuronide and sulfate. **Pass:** intact prodrug ≥5% of dose in portal plasma and parent oral AUC ≥3-fold over an equimolar parent dose.

**Gate 4 — human exploratory PK.** A microdose or single-ascending-dose study with the same four-analyte panel. **Pass:** the Gate-3 fold gain reproduces, with a linear dose-proportionality check.

**Gate 5 — PD bridge.** PBMC acetylated-p53 or acetylated-FOXO as an unvalidated SIRT1-activity surrogate; interpreted as hypothesis-generating. **Pass:** a dose-ordered change across the exposure range, with an explicit statement that the assay is unvalidated.

## Monitoring and stop criteria

Per candidate and per gate, the stop rules are the failure conditions above. Across the programme:

- halt any candidate whose promoiety is not released to parent in the target compartment (intact promoiety recovered in tissue at the end of the study);
- halt any candidate whose only effect is a shift from one conjugate to another (same total conjugated exposure, no parent gain);
- halt the whole oral programme if Gate 3 is missed by all three first-wave candidates — the potency ceiling then binds and the right move is a potency-first molecule ([[SRT1720]] class), not more prodrug chemistry;
- halt any chalcone candidate on a glutathione-adduct signal or thiol reactivity increase over the parent;
- halt the STS-sulfate branch (R8, F5) if steroid sulfatase does not cleave the aryl sulfate at a measurable rate in cell homogenate.

## Key risks and countermeasures

- **Wrong-compartment release.** Countermeasure: portal sampling at Gate 3; the intact-prodrug fraction is the primary readout, not parent AUC.
- **Analyte confusion.** Parent, glucuronide, sulfate, methylated metabolite and intact prodrug are five species. Countermeasure: one validated LC-MS/MS panel covering all five at every gate.
- **Chalcone Michael-acceptor liability.** Countermeasure: exclude the chalcones from the first wave; keep the enone unmasked in any chalcone design.
- **Catechol COMT diversion (piceatannol, fisetin, quercetin).** Countermeasure: measure the methylated metabolite alongside parent; acetonide lock only where the methylated species is not itself active.
- **Hormetic inversion.** Raising systemic exposure can move the compound out of its adaptive window rather than deepen the effect (Tier 5, vault: [[Hormetin]], [[Dietary Hormesis]]). Countermeasure: dose-response in the PD bridge, not a single dose level.
- **Interaction load.** Resveratrol inhibits cytochrome P450 isoforms and has a documented interaction class against statins, calcium channel blockers and amiodarone-class antiarrhythmics; [[Quercetin]] and [[Piperine]] would block phase II conjugation non-selectively (Tier 5, vault: [[Resveratrol]]). Countermeasure: a cytochrome and UGT/SULT inhibition screen for every candidate before Gate 4.
- **Stilbene isomerisation and promoiety impurities.** Countermeasure: trans-content specification and impurity limits written into the batch release criteria at Gate 1.

## Research roadmap

Cheapest-first, in execution order:

1. **Gate 0 engagement assay** — the single experiment that decides whether any of this proceeds. Recombinant SIRT1, unmodified acetylated peptide, E230K control, 1–10 µM.
2. **STS aryl-sulfate hydrolysis** — cell-homogenate assay for resveratrol-3-O-sulfate and fisetin-3-O-sulfate; decides R8/F5 before any synthesis.
3. **Synthesis of the first wave** — R4 (bis-valyl or bis-isoleucyl ester), R3 (bis-isopropyl carbonate), Q2 spiraeoside (or natural-source isolation), F1 (fisetin diacetate) in sufficient quantity for Gates 1–3. Note: natural-source isolation of spiraeoside, isoquercitrin, piceid, isoliquiritin and the natural chalcone glycosides is cheaper than synthesis and gives a reference standard simultaneously.
4. **Gate 1 stability panel** — gastric, intestinal and plasma stability for all first-wave candidates.
5. **Gate 2 Caco-2 and S9 first-pass panel** — permeability, efflux ratio, conjugate formation.
6. **Gate 3 rodent PK with portal sampling** — parent, prodrug and conjugate panel.
7. **Gate 4 human exploratory PK** on the one candidate that clears Gate 3.
8. **Gate 5 PD bridge** — PBMC acetylated-p53/FOXO, explicitly unvalidated.

Recommended biomarkers: plasma and portal parent, intact prodrug, glucuronide and sulfate; tissue parent concentration in the tissue named by the indication; PBMC acetylated-p53/FOXO; and, if a redox mechanism is invoked, Nrf2-target transcripts in PBMC.

## Safety boundary

This is a medicinal chemistry research design, not medical advice and not a dosing or synthesis-route document for human use. No human dosing regimen is provided. Resveratrol at gram doses causes gastrointestinal adverse events and inhibits cytochrome P450 isoforms, with a documented interaction class against statins, calcium channel blockers and amiodarone-type antiarrhythmics; quercetin and piperine inhibit phase II conjugation non-selectively and raise co-administered drug exposure. Chalcone candidates carry Michael-acceptor thiol reactivity. Any clinical translation, formulation or administration decision belongs with a qualified clinician and a pharmaceutical development team.

## Documents

- [[task_output_resveratrol_prodrug_bioavailability_17_Dec_2026]] — the feasibility assessment this design implements.
- [[_document_ - Sirtuin activators (Alcain and Villalba 2009)|Alcaín & Villalba, 2009]] — the polyphenol series, the 4–8 fold versus 13-fold activation comparison, the exposure gap, the fluorophore-substrate caveat, SRT501's +11% bioavailability.
- [[_document_ - The Sirtuin System The Holy Grail of Resveratrol?|The Sirtuin System: The Holy Grail of Resveratrol?]] — resveratrol bioavailability, cytochrome P450 catabolism and short half-life.
- [[_document_ - Fisetin—In Search of Better Bioavailability—From Macro to Nano Modifications A Review|Szymczak & Cielecka-Piontek, 2023 (PMID 37762460)]] — fisetin 44.1% oral bioavailability and nanodelivery AUC gains.
- [[_document_ - SIRT1 Protein roles at the nexus of health, disease, and therapeutics|SIRT1 at the nexus of health, disease and therapeutics]] — resveratrol lipophilicity, high absorption, rapid metabolism.

## Connections

- [[Prodrug]] ↔ [[Resveratrol]]: the design target.
- [[Resveratrol]] ↔ [[Bioavailability]]: the gap being engineered against.
- [[Piceatannol]] ↔ [[Resveratrol]]: piceatannol is a resveratrol metabolite, so parent dosing already delivers it — measure before designing a separate prodrug.
- [[Fisetin]] ↔ [[Geraldol]]: the active methylated metabolite that constrains the acetonide design.
- [[Pterostilbene]] ↔ [[Resveratrol]]: the methylated analogue is the permanent-mask benchmark, not a prodrug.
- [[Sirtuin Fluorimetric Activity]] ↔ [[STACs]]: the assay caveat that Gate 0 resolves before any chemistry spend.
- [[Quercetin]] ↔ [[Bioavailability]]: the one congener with human glycoside absorption data — the benchmark for the whole series.
- [[SRT501]] ↔ [[Resveratrol]]: the formulation-only bound of +11%.

## Linking Summary

- New links added: [[Prodrug]], [[Resveratrol]], [[Bioavailability]], [[Piceatannol]], [[Butein]], [[Isoliquiritigenin]], [[Fisetin]], [[Quercetin]], [[Polyphenols]], [[Stilbene]], [[Stilbenoid]], [[Pterostilbene]], [[STACs]], [[SIRT1]], [[SRT501]], [[SRT1720]], [[Sirtuin Fluorimetric Activity]], [[Allosteric Activator]], [[COMT]], [[AMPK]], [[Piperine]], [[Geraldol]], [[Hormetin]], [[Dietary Hormesis]].
- New entity notes to create: [[Glucuronidation]], [[Sulfation]], [[Phase II Metabolism]], [[CYP1B1]], [[Piceid]], [[Steroid Sulfatase]], [[PEPT1]], [[Carboxylesterase]], [[Alkaline Phosphatase]], [[Beta-glucuronidase]], [[Chylomicron]], [[Lymphatic Transport]], [[Gut Microbiota]], [[Acetonide]], [[Resveratrol-3-O-glucuronide]].
- Strong connections to strengthen: [[Prodrug]] ↔ [[Resveratrol]]; [[Bioavailability]] ↔ [[Resveratrol]]; [[Quercetin]] ↔ [[Bioavailability]].
