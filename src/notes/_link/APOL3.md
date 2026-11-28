---
title: APOL3
description: Interferon-gamma-inducible member of the primate apolipoprotein L family; an antibacterial effector that, after lysosomal damage, is recruited to permeabilized mitochondria and solubilizes cardiolipin to release mtDNA and trigger cGAS-STING-dependent type I interferon.
protected: false
created: 2026-11-27
updated: 2026-11-27
tags:
  - protein
  - innate-immunity
  - antimicrobial
aliases:
  - Apolipoprotein L3
  - APOL3 protein
---

# APOL3

**APOL3** (apolipoprotein L3) is a member of the primate-specific [[Apolipoprotein L|apolipoprotein L (APOL) family]], a cluster of six genes on human chromosome 22. It is an intracellular antibacterial restriction factor and, as reported by Ritacco et al. (2026), an immune-inducible effector that couples lysosomal damage to mitochondrial DNA efflux and type I interferon production.

## Structure and Activity

- A 398-residue protein with a signal peptide and a pore-forming domain built from hydrophobic amphipathic α-helices (helices 2–5) that insert into anionic membranes.
- The detergent-like mechanism extracts membrane anionic lipids — chiefly [[Cardiolipin]] — into soluble lipoprotein particles. Against Gram-negative bacteria this dissolves the inner membrane and generates discoidal lipoprotein particles that kill the organism (Gaudet et al., 2021).
- APOL3 coats cytosol-invasive bacteria such as *Salmonella enterica* Typhimurium, and is also recruited to leaky [[Lysosome|lysosomes]] after sterile insults, indicating that its primary trigger is membrane damage rather than a bacterial receptor.

## Interferon-gamma Priming

- APOL3 expression is induced by [[Interferon-gamma]] (type II IFN) and not by [[Type I Interferon|type I interferon]], which is the pathway APOL3 itself activates; the asymmetry prevents a pro-inflammatory feed-forward loop.
- In differentiated THP-1 macrophages, IFN-γ priming together with IL-1β is required for APOL3 protein expression.

## Coupling Lysosomal Damage to mtDNA Efflux

> [!info] Source: [[_document_ - Mitochondria-lysosome crosstalk in health and disease]]
> Following IFN-γ priming, the antibacterial protein [[APOL3]] senses lysosomal membrane damage and is recruited to mitochondria already undergoing [[BAK|BAK1]]/[[BAX]]-dependent [[Mitochondrial outer membrane permeabilization|outer membrane permeabilization]], where it selectively permeabilizes the [[Inner Mitochondrial Membrane|inner membrane]] by solubilizing [[Cardiolipin]], potentiating mtDNA efflux and downstream [[cGAS-STING Pathway|cGAS–STING]]-dependent [[Type I Interferon|type I interferon]] production (Ritacco et al., 2026).

- **Damage sensing.** APOL3 forms puncta on damaged lysosomes within ~30 min of lysosomal membrane permeabilization, then translocates to mitochondria 2 h after removal of the insult; 5–20% of mitochondrial volume is targeted.
- **MOMP dependence.** In BAK/BAX double-knockout cells APOL3 remains at lysosomes and fails to target mitochondria; the requirement is sub-lethal MOMP (~12.5% of mitochondria after a 2 h lysosomotropic-agent pulse), not apoptosis.
- **Cardiolipin externalization.** MOMP-exposed mitochondria externalize cardiolipin from the IMM to the OMM via the scramblase [[PLSCR3]]; APOL3 colocalizes with saponin-accessible cardiolipin, and PLSCR3 deletion abolishes mitochondrial targeting, mtDNA efflux, IRF3 activation, and ISG induction.
- **Inner-membrane permeabilization.** Recombinant APOL3 permeabilizes IMM-mimetic but not OMM-mimetic liposomes; cardiolipin content governs bilayer sensitivity, and APOL3 solubilizes 13.7 ± 4.8% of input cardiolipin versus <1% of input phosphatidylethanolamine. In reconstituted mitochondria, rBAX alone released 11.2 ± 4.3% of mtDNA, while rBAX plus rAPOL3 released 53.4 ± 8.1%.
- **Mutants.** A four-phenylalanine-to-serine mutant in the hydrophobic face of amphipathic helices 2 and 3 abolishes permeabilizing activity; a cytosol-targeting mutant fails to form mitochondrial puncta. Both activities are required for mtDNA release and IRF3 activation in cells.
- **Signaling output.** Cytosolic mtDNA is bound by [[cGAS]] and activates [[cGAS-STING Pathway|cGAS–STING]] to produce [[Type I Interferon|IFN-β]]; cells lacking cGAS or STING phenocopy APOL3 deletion. mtDNA depletion with 2′,3′-dideoxycytidine abolishes the response.
- **Antiviral consequence.** APOL3-dependent IFN-β restricts adenovirus, and blocking endogenous type I IFN signaling with anti-IFNAR antibody abolishes the restriction. Type I IFN induction occurs without caspase-dependent apoptosis.

## Physiological and Disease Context

- APOL3 has been reported to regulate mitophagy in podocytes; in the lysosomal-damage setting its mitochondrial trafficking is enhanced in Parkin-deficient cells, and mitophagy induction with urolithin A suppresses APOL3-dependent IRF3 activation.
- The pathway operates in primary human airway epithelial cells exposed to TiO2 nanoparticles, where IFN-γ priming, APOL3, PLSCR3, and cGAS are each required for IFN-β output; APOL3 and PLSCR3 also reduce mitochondrial membrane potential in those cells.
- Because IFN-γ response signatures dominate the transcriptomes of many pro-inflammatory and autoimmune diseases, the authors propose that APOL3-mediated potentiation of damage responses may participate in disease pathogenesis rather than only marking it.

## Documents

- [[_document_ - Mitochondria-lysosome crosstalk in health and disease]] — APOL3 as an amplifier of the lysosome-to-mitochondria damage signal.

## Connections

- [[Lysosome]] — Origin of the membrane damage that triggers APOL3 recruitment and mitochondrial targeting.
- [[Mitochondrial outer membrane permeabilization]] — BAK/BAX-dependent event that exposes cardiolipin and recruits APOL3.
- [[BAK]] — BAK1 partner whose macropores are required for APOL3 mitochondrial targeting.
- [[BAX]] — BAX partner whose macropores are required for APOL3 mitochondrial targeting.
- [[Cardiolipin]] — Lipid solubilized by APOL3 to permeabilize the inner membrane.
- [[PLSCR3]] — Scramblase that externalizes cardiolipin and thereby recruits APOL3.
- [[Inner Mitochondrial Membrane]] — Membrane selectively permeabilized by APOL3.
- [[Mitochondrial DNA]] — Payload whose efflux APOL3 potentiates.
- [[cGAS-STING Pathway]] — Downstream pathway activated by released mtDNA.
- [[cGAS]] — DNA sensor bound by mtDNA released through the APOL3 route.
- [[STING]] — Required for the type I interferon output.
- [[Type I Interferon]] — Interferon class whose production the APOL3 route potentiates.
- [[Interferon-gamma]] — Type II interferon that induces APOL3 expression and primes the pathway.
- [[IRF3]] — Transcription factor activated downstream of APOL3-dependent mtDNA release.
- [[Apolipoprotein L]] — Primate-specific gene family to which APOL3 belongs.
- [[Parkin]] — Mitophagy factor whose loss enhances APOL3 mitochondrial trafficking.
- [[Mitophagy]] — Process that suppresses APOL3-dependent signaling when induced.
- [[Urolithin A]] — Mitophagy inducer that dampens APOL3-dependent IRF3 activation.
- [[Mdivi-1]] — Mitophagy inhibitor used to test the route by which APOL3 reaches mitochondria.
- [[Salmonella enterica]] — Cytosol-invasive bacterium coated and killed by APOL3.

## Linking Summary

- New links added: [[Apolipoprotein L]], [[Lysosome]], [[Mitochondrial outer membrane permeabilization]], [[BAK]], [[BAX]], [[Cardiolipin]], [[PLSCR3]], [[Inner Mitochondrial Membrane]], [[Mitochondrial DNA]], [[cGAS-STING Pathway]], [[cGAS]], [[STING]], [[Type I Interferon]], [[Interferon-gamma]], [[IRF3]], [[Parkin]], [[Mitophagy]], [[Urolithin A]], [[Mdivi-1]], [[Salmonella enterica]]
- Strong connections to strengthen: [[APOL3]] ↔ [[Cardiolipin]], [[APOL3]] ↔ [[Mitochondrial outer membrane permeabilization]], [[APOL3]] ↔ [[Mitochondrial DNA]], [[APOL3]] ↔ [[cGAS-STING Pathway]]
