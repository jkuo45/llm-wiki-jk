---
title: Necroptosis induced by RIPK3 requires MLKL but not Drp1
source: https://pmc.ncbi.nlm.nih.gov/articles/PMC3944236/
author:
  - D M Moujalled
  - W D Cook
  - J M Murphy
  - D L Vaux
published: 2014-02-27
created: 2026-12-14
description: Moujalled et al. 2014 — in immortalized mouse embryonic fibroblasts, coumermycin-dimerized RIPK3-gyrase kills through MLKL but not DRP1; QVD partitions caspase-dependent apoptosis from MLKL-dependent necroptosis, and dominant-active MLKL Q343A/SSEE kills Drp1−/− MEFs independently of caspase activity.
tags:
  - clippings
  - cell-death
  - necroptosis
---

# Necroptosis induced by RIPK3 requires MLKL but not Drp1 (Moujalled et al. 2014)

## Abstract

[[Necroptosis]] is a mechanism by which cells can kill themselves that does not require caspase activity or the presence of the pro-apoptotic [[Bcl-2 family]] members [[BAX|Bax]] or [[BAK|Bak]]. It has been reported that [[RIPK3]] (receptor interacting protein kinase 3) activates [[MLKL]] (mixed lineage kinase domain-like) to cause cell death that requires dynamin-related protein 1 ([[DRP1|Drp1]]), because survival was increased in cells depleted of Drp1 or treated with the Drp1 inhibitor [[Mdivi-1|mdivi-1]]. To analyze necroptosis in a system that does not require addition of tumor necrosis factor ([[TNFα|TNF]]), we used a construct that allows RIPK3 to be induced in cells, and then dimerized via an *E. coli* gyrase domain fused to its carboxyl-terminus, using the dimeric gyrase binding antibiotic coumermycin. We have previously shown elsewhere that RIPK3 dimerized in this manner not only induces necroptosis but also [[Apoptosis|apoptosis]], which can be inhibited by the broad-spectrum caspase inhibitor [[Q-VD-OPh]] (QVD). In response to RIPK3 dimerization, wild-type mouse embryonic fibroblasts ([[MEF|MEFs]]) underwent cell death that was reduced but not completely blocked by QVD. In contrast, death upon dimerization of RIPK3 in *Mlkl*^*−/−*^ MEFs was completely inhibited with QVD, confirming that MLKL is required for necroptosis. Similar to wild-type MEFs, most *Drp1*^*−/−*^ MEFs died when RIPK3 was activated, even in the presence of QVD. Furthermore, overexpression of wild-type MLKL or dominant active mutants of MLKL (Q343A or S345E/S347E) caused death of wild-type and *Drp1*^*−/−*^ MEFs that was not inhibited with QVD. These results indicate that necroptosis caused by RIPK3 requires MLKL but not Drp1.

## How to read this paper

> [!info]
> **Central claim.** In mouse embryonic fibroblasts (MEFs), dimerised [[RIPK3]] kills cells through [[MLKL]], but the mitochondrial fission GTPase [[DRP1|Drp1]] is dispensable for that death. This contradicts the Sun/Wang model (refs 14–15), in which MLKL acts via [[PGAM5]]-mediated activation of Drp1 and [[Mitochondrial Fission|mitochondrial fragmentation]] as an essential step.

### The disputed model vs. what is tested here

```mermaid
flowchart LR
    TNF["TNF / death-receptor ligation"] --> RIPK3["RIPK3 activation<br/>(phosphorylates MLKL)"]
    RIPK3 --> MLKL["phospho-MLKL"]
    MLKL --> PGAM5["PGAM5 recruitment"]
    PGAM5 --> Drp1["Drp1 dephosphorylated at Ser637<br/>(GTPase active)"]
    Drp1 --> Frag["mitochondrial fragmentation"]
    Frag --> Death["necroptotic death"]
    MLKL -.->|"this paper: direct test"| Death
    classDef disputed stroke-dasharray:5 5;
    class PGAM5,Drp1,Frag disputed
```

Dashed nodes are the steps Sun/Wang proposed as obligatory and this paper tests (and rejects for Drp1). The paper does **not** re-test PGAM5 directly; it cites ref 24 for PGAM5 being dispensable.

### Why the RIPK3-gyrase system?

TNF receptor signalling activates [[NF-κB]], AP-1, apoptosis and necroptosis simultaneously, so TNF-based assays cannot attribute death to one pathway. The construct used here separates two switches:

- **4HT (4-hydroxytamoxifen)** — turns *on expression* of the RIPK3-gyrase fusion protein. Expression alone kills few cells.
- **Coumermycin** — dimerises the gyrase domain, switching RIPK3 kinase activity *on*.

Adding the pan-caspase inhibitor **QVD/Q-VD-OPh** before dimerisation then partitions death into a caspase-dependent (apoptotic) fraction, blocked by QVD, and a caspase-independent (necroptotic) fraction, which should persist only if MLKL is present.

### Logic of the key experiment (Figure 2b)

| Cells | RIPK3 dimerised | + QVD | Death | Interpretation |
|---|---|---|---|---|
| WT | yes | no | ~70% die | RIPK3 triggers apoptosis **and** necroptosis |
| WT | yes | yes | ~half die | caspase-independent fraction remains |
| *Mlkl* −/− | yes | yes | ≈ untreated | **no necroptosis without MLKL**; residual death was all apoptosis |
| *Drp1* −/− | yes | yes | cells still die | necroptosis proceeds **without Drp1** |

Two corroborating tests: (i) the Drp1 GTPase inhibitor [[Mdivi-1|mdivi-1]] does not protect WT cells (Fig. 2c–d); (ii) overexpressed constitutively active MLKL (Q343A, or the phosphomimetic SSEE mutant, §Results) kills *Drp1* −/− cells in a QVD-insensitive manner (Fig. 3). The genetic knockout is the primary evidence; mdivi-1 is supportive only.

> [!warning]
> **Experimental caveat flagged in the paper itself.** *Drp1* −/− MEFs have no detectable endogenous RIPK3 or MLKL (Fig. 1a) and die more slowly from TNF + SMAC-mimetic apoptosis (onset 48 h vs. 24 h in WT, Fig. 1d; restored by re-expressing Drp1, Fig. 1e–f). Reduced killing of *Drp1* −/− cells in Fig. 3c–d is therefore partly explained by missing RIPK3, which is why the authors co-express RIPK3-gyrase and use ready-activated MLKL mutants. Drp1 loss *delays* apoptosis; it does not block it.

### Notation and mutant names

- Italic with superscripts, e.g. *Mlkl* −/−, *Drp1* −/−: mouse **gene knockout** (both copies deleted). Roman MLKL / Drp1: the **proteins**.
- **Q343A**: MLKL point mutant (Gln343→Ala) reported as dominant-active (ref 24). **SSEE**: Ser345Glu/Ser347Glu double mutant — the glutamates mimic RIPK3 phosphorylation of Ser345/Ser347, so MLKL is active without upstream RIPK3. (The sentence describing SSEE construction in §Results has the substitution direction reversed relative to the mutant name.)
- **WT**: wild type.

### Glossary of abbreviations used in this paper

| Abbreviation | Meaning |
|---|---|
| TNF / TNFR1 | tumour necrosis factor / [[TNFR1|TNF receptor 1]] |
| RIPK1, RIPK3 (RIP1, RIP3 in older refs) | receptor-interacting protein kinases 1 and 3 |
| MLKL | mixed lineage kinase domain-like (a pseudokinase; the necroptosis executioner) |
| Drp1 | dynamin-related protein 1, a GTPase driving mitochondrial fission (mouse gene *Dnm1l*) |
| PGAM5 | phosphoglycerate mutase family member 5, mitochondrial phosphatase |
| Bax / Bak; Bcl-2 | pro-apoptotic effectors of mitochondrial outer-membrane permeabilisation; anti-apoptotic [[Bcl-2]] |
| Apaf-1 | apoptotic peptidase activating factor 1 (apoptosome scaffold) |
| FADD | Fas-associated death domain protein (adaptor to caspase-8) |
| IAP / cIAP1; SMAC-mimetic | inhibitor of apoptosis proteins (cellular IAP1); small molecules that mimic [[Smac DIABLO|SMAC/DIABLO]] and antagonise IAPs, sensitising cells to TNF-induced death |
| zVAD-fmk; QVD / Q-VD-OPh | pan-caspase inhibitors (QVD is the cell-stable one used here) |
| Nec-1 | necrostatin-1, RIPK1 kinase inhibitor (refs 12–13) |
| MEF | mouse embryonic fibroblast |
| PI | [[Propidium Iodide|propidium iodide]] (membrane-impermeant DNA dye; PI-positive = dead) |
| 4HT; dox | 4-hydroxytamoxifen (expression switch); doxycycline (expression switch for MLKL/Drp1 constructs) |
| mdivi-1 | reported Drp1 GTPase inhibitor (“mitochondrial division inhibitor-1”) |
| shRNA | short hairpin RNA (knockdown reagent) |
| DMEM; SV40 | Dulbecco’s modified Eagle medium; simian virus 40 (immortalising T antigen) |

> [!note]
> **Figures.** The clippings source omitted the three figures and their legends. Panel-by-panel legends restored from the PMC version are collected under [Figure legends](#figure-legends) at the end of this file; the images themselves are at the [PMC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3944236/).


Most cells in metazoans do not die because they are damaged or lack nutrients; they die because they kill themselves through activation of a mechanism that has evolved for that purpose. One of the best-characterized mechanisms for cell suicide involves release of proteins from the mitochondria via Bax or Bak, the two pro-apoptotic members of the Bcl-2 family.<sup>[1](#ref-1), [2](#ref-2)</sup> When released, [[Cytochrome c|cytochrome *c*]] enters the cytoplasm and binds to [[Apaf-1]] (apoptotic peptidase activating factor 1), which activates [[Caspase-9|caspase 9]] and [[Caspase-3|caspase 3]], and the cell dies by [[Apoptosis|apoptosis]].<sup>[3](#ref-3), [4](#ref-4)</sup> This cell death mechanism can be blocked by overexpression of Bcl-2, or by deletion of genes for Bax and Bak.

Another way that apoptosis can be induced is following ligation of members of the tumor necrosis factor receptor (TNFR) superfamily known as ‘death receptors' such as [[TNFR1]], CD95, and TRAIL receptors that can signal through [[FADD]] (Fas-associated death domain protein) to activate [[Caspase-8|caspase 8]].<sup>[5](#ref-5), [6](#ref-6), [7](#ref-7)</sup> Yet another mechanism for cell death is via activation of caspase 1 by one of several kinds of inflammasomes, a process termed ‘[[Pyroptosis|pyroptosis]]'. In these cases, cell death can be blocked by a broad-spectrum caspase inhibitor, such as [[Z-VAD-FMK|zVAD-fmk]] or QVD-OPh.<sup>[8](#ref-8), [9](#ref-9), [10](#ref-10)</sup>

The term ‘[[Necroptosis|necroptosis]]' is used to describe a form of cell death that is not blocked by caspase inhibitors or by overexpression of anti-apoptotic Bcl-2 family members. Typically, necroptosis has been observed when certain cell lines such as L929 fibroblasts or Jurkat T cells are exposed to TNF, CD95 Ligand, or TRAIL in the presence of a broad-spectrum caspase inhibitor such as zVAD-fmk.<sup>[11](#ref-11)</sup>

Degterev *et al.*<sup>[12](#ref-12)</sup> identified [[Necrostatin-1|necrostatin-1]] (nec-1) in a screen for small molecules that would inhibit death of monocytic U937 cells treated with TNF plus zVAD-fmk, and later showed that it functioned by inhibiting the kinase activity of receptor interacting protein kinase 1 ([[RIPK1]]).<sup>[13](#ref-13)</sup> In a similar screen, Sun *et al.*<sup>[14](#ref-14)</sup> studied necroptosis in colon cancer HT-29 cells and FADD mutant Jurkat cells treated with a combination of TNF, a [[Smac mimetics|SMAC-mimetic]] (SMAC = second mitochondria-derived activator of caspases) [[Inhibitor of Apoptosis Proteins|IAP]] (inhibitor of apoptosis protein) antagonist, and zVAD-fmk (a pan-caspase inhibitor), and found that RIPK3 (receptor interacting protein kinase 3) and MLKL (mixed lineage kinase domain-like) were required for cell death. In an accompanying paper, they reported that MLKL was activated by RIPK3, and killed by a process requiring PGAM5 (phosphoglycerate mutase family member 5, a mitochondrial phosphatase), dynamin-related protein 1 (Drp1), and [[Reactive Oxygen Species|reactive oxygen species (ROS)]].<sup>[15](#ref-15)</sup>

We previously reported that RIPK1 is not essential for TNF to trigger necroptosis of mouse embryonic fibroblasts (MEFs) when RIPK3 levels were elevated.<sup>[16](#ref-16)</sup> Therefore, depending on the cellular context, necroptosis can be executed by a mechanism independent of RIPK1. In this study, we aimed to determine the requirements for MLKL and Drp1 for necroptosis.

In addition to triggering cell death, the receptors for TNF, CD95L, and TRAIL activate many other pathways, such as the AP-1 (jun/fos) and NF-*κ*B transcription factor signaling pathways,<sup>[17](#ref-17), [18](#ref-18), [19](#ref-19)</sup> that can cause a wide variety of changes in the cell. To avoid such epiphenomena, so that necroptosis can be induced without the need for addition of a death receptor ligand, we developed a model in which RIPK3 can be activated directly by induced dimerization.<sup>[20](#ref-20)</sup> In this construct, a domain of *E. coli* gyrase (a bacterial type II topoisomerase, used here purely as a chemically dimerisable module) is fused to the carboxyl terminus of RIPK3. When the divalent antibiotic coumermycin is added to cells, it binds to this fusion protein and causes it to dimerize.<sup>[21](#ref-21)</sup>

Sun *et al.*<sup>[14](#ref-14)</sup> reported that for RIPK3 to cause cell death, it must phosphorylate MLKL, which associates with the mitochondrial phosphatase PGAM5, that in turn recruits Drp1 and dephosphorylates it at serine 637, thereby activating its GTPase activity.<sup>[15](#ref-15)</sup> Active Drp1 was proposed to cause mitochondrial fragmentation that was essential for necroptosis to occur.<sup>[15](#ref-15)</sup>

To look at the requirements for MLKL and Drp1 in necroptosis induced by dimerization of RIPK3, we made stable cell lines from wild-type (WT), *Mlkl*^*−/−*^, and *Drp1*^*−/−*^ MEFs that bore a 4-hydroxytamoxifen (4HT)-inducible RIPK3-gyrase construct, and tested whether induction and forced dimerization of RIPK3 could induce cell death. We found that dimerization of RIPK3 induced death of WT, *Drp1*^*−/−*^ and *Mlkl*^*−/−*^ MEFs. In addition, overexpression of dominant active MLKL mutants (Q343A or S345E/S347E) was sufficient to induce death of both WT and *Drp1*^*−/−*^ MEFs. These results demonstrate that [[MLKL]] is required for RIPK3-induced [[Necroptosis|necroptosis]] but [[DRP1|Drp1]] is not.


## Results


### Addition of TNF plus smac-mimetic causes WT, *Mlkl*^*−/−*^, and *Drp1*^*−/−*^ MEFs to die by apoptosis, rather than necroptosis

To confirm the genotype of *Mlkl*^*−/−*^ and *Drp1*^*−/−*^ MEFs, we analyzed them by western blot. Probing for MLKL or Drp1 confirmed the deletion of these genes in the respective gene-deleted MEFs (Figure 1a). However, we found that unlike WT MEFs, *Drp1*^*−/−*^ MEFs did not express detectable levels of RIPK3 or MLKL.

As we had previously found that treatment of MEFs with TNF plus smac-mimetic induced cell death by a caspase-8-dependent apoptotic mechanism,<sup>[16](#ref-16)</sup> we compared the sensitivity of WT, *Mlkl*^*−/−*^, and *Drp1*^*−/−*^ MEFs with killing by TNF plus smac-mimetic. We found that like WT MEFs, the *Mlkl*^*−/−*^ MEFs died in response to TNF plus smac-mimetic (Figures 1b and c). Furthermore, because death of the cells could be inhibited by pretreatment with the broad-spectrum caspase inhibitor [[Q-VD-OPh]], it was caspase dependent. In contrast to the WT and *Mlkl*^*−/−*^ MEFs, at 24 h, most of the *Drp1*^*−/−*^ MEFs remained propidium iodide (PI) negative (viable) (Figure 1d). This is consistent with reports showing that apoptosis, measured by cytochrome *c* release, caspase activation, and nuclear DNA fragmentation, is delayed in MEFs derived from *Drp1*^*−/−*^ mice, but that cell death still occurred.<sup>[22](#ref-22), [23](#ref-23)</sup> We therefore extended treatment of the cells with TNF plus smac-mimetic, and found that increasing numbers of *Drp1*^*−/−*^ MEFs died by 48 and 72 h (Figure 1d).

To confirm that this delay in caspase-dependent apoptosis was due to absence of Drp1, we reconstituted the *Drp1*^*−/−*^ MEFs with a doxycycline-inducible Drp1 construct (Figure 1e) and, following induction of Drp1 with doxycycline, treated the cells with TNF plus smac-mimetic. When Drp1 was restored, TNF plus smac-mimetic treatment induced cell death at a similar rate as in WT MEFs (Figure 1f). This indicates that neither MLKL nor Drp1 is essential for apoptosis induced by TNF plus smac-mimetic treatment, and this cell death is a caspase-dependent process.


### Necroptosis induced by RIPK3 dimerization occurs independently of Drp1

The requirement for particular proteins to act downstream of MLKL in necroptosis is controversial. Wang *et al.*<sup>[15](#ref-15)</sup> reported that for TNF plus smac-mimetic plus z-VAD-fmk to cause necroptosis, Drp1 had to be recruited to the [[necrosome]] (the RIPK1–RIPK3 signalling scaffold complex) by PGAM5S and to be activated by dephosphorylation. Moreover, knockdown of PGAM5S or Drp1 prevented the cells from dying, suggesting that the activation of Drp1 by PGAM5S was essential for death to occur. However, in both WT MEFs and L929 fibroblastoid cells, shRNA (short hairpin RNA)-mediated knockdown of PGAM5 failed to protect them from necroptosis induced by TNF plus smac-mimetic plus QVD,<sup>[24](#ref-24)</sup> arguing that PGAM5 is dispensable for necroptosis.

To test the requirement of Drp1 in necroptosis in a system in which RIPK3 could be activated directly, and without the need for addition of TNF or smac-mimetic, we stably expressed a 4HT-inducible FLAG-tagged RIPK3-gyrase construct that could be induced to dimerize by addition of the antibiotic coumermycin.<sup>[21](#ref-21)</sup> Elsewhere, we have reported that expression and dimerization of RIPK3-gyrase caused WT MEFs to die.<sup>[20](#ref-20)</sup> Using this system, we introduced the RIPK3-gyrase construct into WT, *Mlkl*^*−/−*^, and *Drp1*^*−/−*^ MEFs, and performed western blot analysis to confirm inducible expression upon addition of 4HT (Figure 2a). We then took WT, *Mlkl*^*−/−*^, and *Drp1*^*−/−*^ MEFs that had, or had not, been pretreated with QVD, and added 4HT and coumermycin to respectively induce and dimerize RIPK3.

Induction of RIPK3-gyrase alone caused little cell death among WT, *Mlkl*^*−/−*^, and *Drp1*^*−/−*^ MEFs, whereas induction and dimerization of RIPK3 induced death of ∼70% of WT, *Mlkl*^*−/−*^, and *Drp1*^*−/−*^ MEFs by 24 h (Figure 2b). Because the percentage of WT MEFs that died was reduced by approximately half by pretreatment with QVD, we believe RIPK3 activation can induce both caspase-dependent and caspase-independent death mechanisms. When RIPK3-gyrase was induced and dimerized in *Mlkl*^*−/−*^ MEFs, pretreatment with QVD gave complete protection, as the percentage of PI staining cells was no different to the untreated cells (Figure 2b, middle panel). This confirms that MLKL is required for the caspase-independent cell death mechanism induced by RIPK3, that is, necroptosis, but not for the cells to die by a caspase-dependent mechanism, that is, apoptosis. These results are also consistent with our previous findings that RIPK3 can also activate caspase 8 to induce cell death by apoptosis.<sup>[16](#ref-16), [20](#ref-20)</sup>

In contrast to the *Mlkl*^*−/−*^ MEFs, some of the *Drp1*^*−/−*^ MEFs still died even when they were pretreated with QVD, suggesting that Drp1 is not essential for necroptosis.

We then tested whether inhibiting the GTPase domain of Drp1 could protect from RIPK3 dimerization-induced cell death. Inhibition of Drp1 by [[Mdivi-1|mdivi-1]] was not able to increase cell survival (Figure 2c) or increase clonogenicity (Figure 2d). This indicates that inhibiting the GTPase domain of Drp1 does not block cell death induced by RIPK3 dimerization. As we had found that cell death is sometimes delayed but not abrogated in the *Drp1*^*−/−*^ MEFs, we tested them further by inducing necroptosis directly by overexpression of MLKL.


### Overexpression of a dominant active form of MLKL induces death of both WT and *Drp1*^*−/−*^ MEFs; Drp1 is not required for necroptosis

To examine whether MLKL can induce death of WT and *Drp1*^*−/−*^ MEFs, we generated doxycycline-inducible constructs encoding WT MLKL, and dominant active (Q343A or S345E/S347E (‘SSEE')) mutant forms of MLKL, and transfected them into WT and *Drp1*^*−/−*^ MEFs. The dominant activity of Q343A MLKL has been described previously,<sup>[24](#ref-24)</sup> whereas the substitution of serines for negatively charged Glu residues in the SSEE mutant was designed to activate MLKL by mimicking phosphorylation of S345 and S347, both of which are known to be RIPK3 substrates.<sup>[24](#ref-24)</sup> Expression of these constructs upon addition of doxycycline was confirmed by western blotting (Figures 3a and e). We then pretreated half of the cultures with QVD, and induced expression of WT or Q343A dominant active MLKL in the WT and *Drp1*^*−/−*^ MEFs. Induction of WT MLKL caused the WT MEFs to die, but there was more cell death following induction of the dominant active Q343A point mutant form of MLKL (Figure 3b). The mechanism of cell death was caspase independent (Figure 3b) because it was not inhibited by the same concentrations of QVD that completely protected *Mlkl*^*−/−*^ MEFs from caspase 8-dependent apoptosis (Figure 2b).

Compared with the WT MEFs, fewer *Drp1*^*−/−*^ MEFs were killed when WT or Q343A dominant active MLKL was induced (Figures 3c and d, Dox stimulation). As we had found that the *Drp1*^*−/−*^ MEFs did not express detectable levels of endogenous RIPK3, whereas the WT MEFs did (Figure 1a), we tested whether coexpression of FLAG-RIPK3-gyrase together with MLKL could increase the number of *Drp1*^*−/−*^ MEFs that died. As shown in Figures 3c and d, induction of FLAG-RIPK3-gyrase together with WT MLKL, or the dominant active Q343A MLKL, caused yet more death among the *Drp1*^*−/−*^ MEFs and, because this was not inhibited by pretreatment with QVD, this indicates that they were dying by necroptosis, in the absence of Drp1. We then tested WT and *Drp1*^*−/−*^ MEFs stably expressing a MLKL SSEE mutant (Figure 3e). As shown in Figures 3f and g, induction of SSEE MLKL in both WT and *Drp1*^*−/−*^ MEFs caused cell death that was not inhibited by QVD, indicating that the cells were dying by necroptosis.


## Discussion

Programmed necrosis or ‘necroptosis' is a mechanism by which cells can kill themselves that does not require Bax or Bak, and does not depend on caspase activity.<sup>[25](#ref-25)</sup> Instead, it has been proposed that necroptosis requires [[RIPK1]], RIPK3, MLKL, PGAM5, and Drp1.<sup>[14](#ref-14), [15](#ref-15)</sup>

Previously, we have shown that if levels of RIPK3 are elevated, TNF can trigger necroptosis in the absence of RIPK1, and hence the requirement for RIPK1 in necroptosis might not be absolute. There is, however, growing evidence that RIPK3 and MLKL are obligatory for necroptosis to occur.<sup>[14](#ref-14), [24](#ref-24)</sup> In contrast, one study examined the requirement for PGAM5 by knocking down its expression, and found that necroptosis was unaffected.<sup>[24](#ref-24)</sup>

Drp1 has been reported to be required for cell death in multiple circumstances. For example, Drp1 was reported to be essential for apoptosis induced by staurosporine, etoposide, and Fas ligation.<sup>[26](#ref-26)</sup> However, these findings have been challenged by others who suggest that Drp1 is not required for Bax/Bak-dependent apoptosis.<sup>[27](#ref-27)</sup>

A requirement for Drp1 in caspase-independent cell death was reported by Bras *et al.*<sup>[28](#ref-28)</sup> They reported that stimulation of chronic lymphocytic leukemia cells with an antibody to CD47 caused activation of serine proteases that allowed Drp1 to translocate to the mitochondria, resulting in their fragmentation, and consequently cell death. Knockdown of Drp1 expression, on the other hand, was shown by Bras *et al.*<sup>[28](#ref-28)</sup> to protect these cells from cell death. Consistent with this report, Wang *et al.*<sup>[15](#ref-15)</sup> found that in RIPK3-induced necrosis, PGAM5 dephosphorylated and hence activated Drp1, which was an obligatory step for necrosis execution.

Here, we directly tested the requirement for Drp1 in cell death induced by activation of RIPK3 by using *Drp1*^*−/−*^ MEFs<sup>[22](#ref-22)</sup> bearing a 4HT-inducible vector encoding a RIPK3-gyrase fusion protein that dimerizes in response to coumermycin.

Consistent with earlier reports showing that loss of Drp1 delays, but does not inhibit, caspase-dependent apoptosis,<sup>[29](#ref-29), [30](#ref-30)</sup> we found that the *Drp1*^*−/−*^ MEFs died more slowly than WT MEFs when treated with TNF plus smac-mimetic, a treatment that causes caspase 8-dependent cell death. Whereas most of the WT MEFs died after 24 h of treatment, the *Drp1*^*−/−*^ MEFs began to die at 48 h, with most dead by 72 h. This shows that there is no absolute requirement for Drp1 for caspase 8-dependent apoptosis.

As we have reported elsewhere that dimerization of RIPK3 was sufficient to cause the death of WT MEFs,<sup>[20](#ref-20)</sup> we tested whether RIPK3 dimerization could induce cell death of *Drp1*^*−/−*^ MEFs. Induction and dimerization of RIPK3 caused death of WT, *Mlkl*^*−/−*^, and *Drp1*^*−/−*^ MEFs. Pretreatment with the caspase inhibitor QVD completely protected the *Mlkl*^*−/−*^ MEFs, indicating that RIPK3 activation can activate caspase-dependent apoptosis, consistent with our previous observations.<sup>[16](#ref-16), [20](#ref-20)</sup> Furthermore, because QVD only gave partial protection to the WT and *Drp1*^*−/−*^ MEFs, RIPK3 activation must have also been able to trigger a caspase-independent cell death mechanism that depended on the presence of MLKL.

Addition of QVD gave partial protection in both WT and *Drp1*^*−/−*^ MEFs, whereas the *Mlkl*^*−/−*^ MEFs were completely protected. This reinforces the notion that MLKL is essential for necroptosis and is activated by phosphorylation by RIPK3,<sup>[14](#ref-14), [24](#ref-24)</sup> but shows that Drp1 is dispensable. This conclusion is also consistent with the failure of Mdivi-1, the specific Drp1 GTPase inhibitor,<sup>[31](#ref-31), [32](#ref-32)</sup> to prevent cell death, as determined by cell viability and clonogenicity assays.

We then tested whether increasing the level of MLKL was sufficient to cause the death of both WT and *Drp1*^*−/−*^ MEFs. Induction of WT MLKL was sufficient to cause death of some WT MEFs, with the dominant active MLKL (Q343A) causing more. Simultaneous induction of both RIPK3-gyrase and WT or Q343A MLKL caused yet more death of the *Drp1*^*−/−*^ MEFs, and because the cells were not protected by QVD, their death was also not dependent on caspase activity. Furthermore, following induction of MLKL SSEE, a more potent dominant active form of MLKL, we observed potent killing of WT and *Drp1*^*−/−*^ MEFs even without overexpression of RIPK3, and this was also not blocked by QVD. These results provide compelling evidence that Drp1 is dispensable for necroptosis execution downstream of MLKL.

Our results question whether dephosphorylation of Drp1 by [[PGAM5]]<sup>[15](#ref-15)</sup> and activation of Drp1 to induce mitochondrial fragmentation<sup>[28](#ref-28), [33](#ref-33)</sup> are obligatory for caspase-independent cell death, but are consistent with RIPK3 and MLKL having essential roles.


## Materials and Methods


### Genetically modified cell lines and mice

Production of MEF lines has been described previously in detail.<sup>[34](#ref-34)</sup> Primary MEFs were generated from E15.5 embryos and then infected with SV40 large T-antigen-expressing lentivirus to generate immortal cell lines. *Mlkl*^*−/−*^ MEFs were produced as previously described.<sup>[16](#ref-16)</sup> *Drp1*^*−/−*^ MEFs were provided by Hiromi Sesaki (Oregon University, Eugene, OR, USA) and were produced as previously described.<sup>[22](#ref-22)</sup>


### Cell Culture, transfections, constructs, and lentiviral infections

Cell lines were maintained at 37°C, 10% CO~2~ in DMEM supplemented with 10% (v/v) fetal bovine serum (Gibco, Melbourne, VIC, Australia), 50 *μ*g/ml penicillin G, 50 U/ml streptomycin, and 2 mM L-glutamine. Mouse FLAG-RIPK3-gyrase was cloned into the 4HT-inducible lentiviral vector pF 5 × UAS.<sup>[34](#ref-34), [35](#ref-35)</sup> The cDNA encoding mouse Drp1 was obtained from David Chan via Addgene (Cambridge, MA, USA) (plasmid 34706) and mouse FLAG Drp1 was cloned into the doxycycline-inducible vector pF TRE3G PGK puro,<sup>[16](#ref-16), [24](#ref-24)</sup> a derivative of the pF 5 × UAS puro vector<sup>[34](#ref-34)</sup> in which the tetracycline-responsive element replaces 5 × UAS, and the 3G transactivator (Tet3G) 2A peptide puro-resistance cassette expressed under the control of a PGK promoter replaces the SV40 Puro cassette. The cDNA-encoding mouse MLKL (residues 1–464; UniProt sequence Q9D2Y4–2; synthesized by DNA2.0, Menlo Park, CA, USA), and Q343A or SSEE mutants generated by oligonucleotide-directed PCR mutagenesis were cloned into pF TRE3G PGK puro and insert sequences were verified (Micromon DNA Sequencing Facility, Clayton, VIC, Australia).

Lentiviruses were generated by transfecting subconfluent 10 cm plates of 293T cells with vector plasmids together with the packaging constructs pCMV-ΔR8 and pVSV-G using Effectene (Qiagen, Chadstone, VIC, Australia) as described previously.<sup>[35](#ref-35)</sup> After 48 h, viral supernatants were collected, filtered, supplemented with 4 *μ*g/ml polybrene, and added to the target MEFs. Stably infected cells were selected in the presence of 5 *μ*g/ml puromycin and 300 *μ*g/ml hygromycin B. Expression of pF 5 × UAS-inducible constructs was induced with 10 nM 4HT unless otherwise indicated.


### Antibodies and chemicals

Primary antibodies used for western blot analysis were anti-FLAG (F-3165; Sigma, Croydon, VIC, Australia), anti-Drp1 (611112; BD Biosciences, North Ryde, NSW, Australia), anti-*β*-actin (A-1978; Sigma), anti-RIPK3 (551042; Pharmingen, North Ryde, NSW, Australia), and anti-MLKL (3H1, generated in-house; available as MABC604; Millipore, Kilsyth, VIC, Australia). The 4HT, doxycycline, coumermycin, and Mdivi-1 were purchased from Sigma and Q-VD-OPh (OPH001) from SM Biochemicals (Anaheim, CA, USA).


### Cell death assays

Cells were seeded at ∼40% confluency onto 12-well tissue culture plates and were allowed to settle for 16–20 h. Where indicated, 10 nM 4HT and/or 700 nM coumermycin or 10 *μ*M Q-VD-OPh were added to cells for 24 h and cell death measured by uptake of PI using a FACScalibur flow cytometer (BD Biosciences). Per sample, 10 000 events were collected, and the percentage of live cells (% PI-negative cells) quantified using WEASEL software (version 2.2.2, WEHI, Melbourne, VIC, Australia).


### Clonogenic survival assay

WT MEFs were plated at equal densities on six-well plates, pretreated with or without 100 *μ*M mdivi-1 for 1 h, and then treated with 10 nM 4HT and/or 700 nM coumermycin to induce or dimerize RIPK3-gyrase for 24 h. After treatment, cells were treated with trypsin, resuspended, washed, and replated. Cells were then grown for 5 days and fixed with glutaraldehyde, and colonies stained with 0.1% (w/v) crystal violet.


### Western blotting

Lysates were prepared in DISC lysis buffer (20 mM Tris-HCl pH 7.4, 150 mM NaCl, 10% glycerol, 10% Triton X-100), supplemented with protease inhibitor cocktail (Roche, Dee Why, NSW, Australia). Protein samples were boiled in reducing loading dye before separation on 4–12% Bis-Tris polyacrylamide gels (Invitrogen, Mulgrave, VIC, Australia), and transferred to Hybond C nitrocellulose membrane (GE, Rydalmere, NSW, Australia) for incubation with specified antibodies. All membrane-blocking steps and antibody dilutions were performed using 5% (v/v) skim milk in PBS containing 0.1% (v/v) Tween-20 phosphate-buffered saline (PBST), and washing steps performed with PBST. Western blots were visualized by enhanced chemiluminescence (GE).


## Figure legends

Restored from the PMC version (https://pmc.ncbi.nlm.nih.gov/articles/PMC3944236/); the figure images were not part of the clipping. Panel letters below match the in-text “(Figure …)” references.

**Figure 1 — Drp1 and MLKL are not required for cell death induced by TNF plus SMAC-mimetic.**
(a) Western blots of WT, *Mlkl* −/− and *Drp1* −/− MEFs probed for MLKL, Drp1, RIPK3 (β-actin loading control). Note *Drp1* −/− MEFs lack detectable RIPK3 and MLKL.
(b–d) WT, *Mlkl* −/− and *Drp1* −/− MEFs treated with 100 ng/ml TNF and/or 500 nM SMAC-mimetic for 24/48/72 h; death read out as propidium iodide (PI) uptake by flow cytometry (n = 3, mean ± s.e.m.).
(e) *Drp1* −/− MEFs infected with doxycycline-inducible FLAG-Drp1; induced 24 h with 1 µg/ml doxycycline, blotted for FLAG/β-actin.
(f) Restoring Drp1 restores the WT rate of TNF + SMAC-mimetic killing at 24 h.

**Figure 2 — Necroptosis induced by RIPK3 dimerisation occurs independently of Drp1.**
(a) WT, *Mlkl* −/− and *Drp1* −/− MEFs expressing 4HT-inducible FLAG-RIPK3-gyrase, ± 10 nM 4HT for 24 h; blotted for FLAG/β-actin.
(b) ± 10 µM QVD pretreatment (1 h), then ± 10 nM 4HT and/or 700 nM coumermycin for 24 h; PI uptake by flow cytometry (n = 3, mean ± s.e.m.). Key panel: QVD fully protects *Mlkl* −/− but only partly protects WT and *Drp1* −/− cells.
(c) WT RIPK3-gyrase MEFs pretreated ± 100 µM mdivi-1 (1 h), then 4HT + coumermycin 24 h; PI uptake. mdivi-1 does not protect.
(d) Same treatment, then replated and grown 5 days; crystal-violet clonogenic survival. mdivi-1 does not protect clone-forming cells.

**Figure 3 — Overexpression of MLKL induces cell death of WT and *Drp1* −/− MEFs.**
(a) Doxycycline-inducible WT MLKL or Q343A MLKL in WT and *Drp1* −/− MEFs; 1 µg/ml doxycycline 24 h; blotted for MLKL/β-actin.
(b) WT MEFs ± 10 µM QVD, then doxycycline 24 h; PI uptake (n = 3). Q343A kills more than WT MLKL; neither is QVD-sensitive.
(c, d) *Drp1* −/− MEFs ± QVD, doxycycline ± 4HT (to co-induce RIPK3-gyrase); PI uptake. Co-inducing RIPK3 increases killing over MLKL alone — consistent with the missing endogenous RIPK3 in *Drp1* −/− cells (Fig. 1a).
(e) Doxycycline-inducible SSEE MLKL; expression confirmed by blot.
(f) WT and *Drp1* −/− MEFs ± QVD, then doxycycline 24 h; PI uptake. SSEE kills both genotypes, QVD-insensitively.
(g) Representative PI contour plots for (f).

## References

<a id="ref-1"></a>1. Korsmeyer SJ, Wei MC, Saito M, Weiler S, Oh KJ, Schlesinger PH. Pro-apoptotic cascade activates BID, which oligomerizes BAK or BAX into pores that result in the release of cytochrome c. *Cell Death Differ.* 2000;7:1166–1173. [DOI](https://doi.org/10.1038/sj.cdd.4400783) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/11175253/)

<a id="ref-2"></a>2. Zong WX, Lindsten T, Ross AJ, MacGregor GR, Thompson CB. BH3-only proteins that bind pro-survival Bcl-2 family members fail to induce apoptosis in the absence of Bax and Bak. *Genes Dev.* 2001;15:1481–1486. [DOI](https://doi.org/10.1101/gad.897601) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/11410528/)

<a id="ref-3"></a>3. Zou H, Li Y, Liu X, Wang X. An APAF-1·cytochrome c multimeric complex is a functional apoptosome that activates procaspase-9. *J Biol Chem.* 1999;274:11549–11556. [DOI](https://doi.org/10.1074/jbc.274.17.11549) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/10206961/)

<a id="ref-4"></a>4. Li P, Nijhawan D, Budihardjo I, Srinivasula SM, Ahmad M, Alnemri ES, et al. Cytochrome c and dATP-dependent formation of Apaf-1/caspase-9 complex initiates an apoptotic protease cascade. *Cell.* 1997;91:479–489. [DOI](https://doi.org/10.1016/s0092-8674(00)80434-1) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/9390557/)

<a id="ref-5"></a>5. Bodmer JL, Holler N, Reynard S, Vinciguerra P, Schneider P, Juo P, et al. TRAIL receptor-2 signals apoptosis through FADD and caspase-8. *Nat Cell Biol.* 2000;2:241–243. [DOI](https://doi.org/10.1038/35008667) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/10783243/)

<a id="ref-6"></a>6. Ashkenazi A, Dixit VM. Death receptors: signaling and modulation. *Science.* 1998;281:1305–1308. [DOI](https://doi.org/10.1126/science.281.5381.1305) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/9721089/)

<a id="ref-7"></a>7. Juo P, Kuo CJ, Yuan J, Blenis J. Essential requirement for caspase-8/FLICE in the initiation of the Fas-induced apoptotic cascade. *Curr Biol.* 1998;8:1001–1008. [DOI](https://doi.org/10.1016/s0960-9822(07)00420-4) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/9740801/)

<a id="ref-8"></a>8. Fernandes-Alnemri T, Wu J, Yu JW, Datta P, Miller B, Jankowski W, et al. The pyroptosome: a supramolecular assembly of ASC dimers mediating inflammatory cell death via caspase-1 activation. *Cell Death Differ.* 2007;14:1590–1604. [DOI](https://doi.org/10.1038/sj.cdd.4402194) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/17599095/)

<a id="ref-9"></a>9. Sokolovska A, Becker CE, Ip WK, Rathinam VA, Brudner M, Paquette N, et al. Activation of caspase-1 by the NLRP3 inflammasome regulates the NADPH oxidase NOX2 to control phagosome function. *Nat Immunol.* 2013;14:543–553. [DOI](https://doi.org/10.1038/ni.2595) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/23644505/)

<a id="ref-10"></a>10. Vince JE, Wong WW, Gentle I, Lawlor KE, Allam R, O’Reilly L, et al. Inhibitor of apoptosis proteins limit RIP3 kinase-dependent interleukin-1 activation. *Immunity.* 2012;36:215–227. [DOI](https://doi.org/10.1016/j.immuni.2012.01.012) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/22365665/)

<a id="ref-11"></a>11. Caserta TM, Smith AN, Gultice AD, Reedy MA, Brown TL. Q-VD-OPh, a broad spectrum caspase inhibitor with potent antiapoptotic properties. *Apoptosis.* 2003;8:345–352. [DOI](https://doi.org/10.1023/a:1024116916932) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/12815277/)

<a id="ref-12"></a>12. Degterev A, Huang Z, Boyce M, Li Y, Jagtap P, Mizushima N, et al. Chemical inhibitor of nonapoptotic cell death with therapeutic potential for ischemic brain injury. *Nat Chem Biol.* 2005;1:112–119. [DOI](https://doi.org/10.1038/nchembio711) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/16408008/)

<a id="ref-13"></a>13. Degterev A, Hitomi J, Germscheid M, Ch’en IL, Korkina O, Teng X, et al. Identification of RIP1 kinase as a specific cellular target of necrostatins. *Nat Chem Biol.* 2008;4:313–321. [DOI](https://doi.org/10.1038/nchembio.83) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/18408713/)

<a id="ref-14"></a>14. Sun L, Wang H, Wang Z, He S, Chen S, Liao D, et al. Mixed lineage kinase domain-like protein mediates necrosis signaling downstream of RIP3 kinase. *Cell.* 2012;148:213–227. [DOI](https://doi.org/10.1016/j.cell.2011.11.031) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/22265413/)

<a id="ref-15"></a>15. Wang Z, Jiang H, Chen S, Du F, Wang X. The mitochondrial phosphatase PGAM5 functions at the convergence point of multiple necrotic death pathways. *Cell.* 2012;148:228–243. [DOI](https://doi.org/10.1016/j.cell.2011.11.030) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/22265414/)

<a id="ref-16"></a>16. Moujalled DM, Cook WD, Okamoto T, Murphy J, Lawlor KE, Vince JE, et al. TNF can activate RIPK3 and cause programmed necrosis in the absence of RIPK1. *Cell Death Dis.* 2013;4:e465. [DOI](https://doi.org/10.1038/cddis.2012.201) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/23328672/)

<a id="ref-17"></a>17. Liu ZG, Hsu H, Goeddel DV, Karin M. Dissection of TNF receptor 1 effector functions: JNK activation is not linked to apoptosis while NF-κB activation prevents cell death. *Cell.* 1996;87:565–576. [DOI](https://doi.org/10.1016/s0092-8674(00)81375-6) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/8898208/)

<a id="ref-18"></a>18. Micheau O, Tschopp J. Induction of TNF receptor I-mediated apoptosis via two sequential signaling complexes. *Cell.* 2003;114:181–190. [DOI](https://doi.org/10.1016/s0092-8674(03)00521-x) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/12887920/)

<a id="ref-19"></a>19. Varfolomeev EE, Ashkenazi A. Tumor necrosis factor: an apoptosis JuNKie. *Cell.* 2004;116:491–497. [DOI](https://doi.org/10.1016/s0092-8674(04)00166-7) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/14980217/)

<a id="ref-20"></a>20. Cook WD, Moujalled DM, Ralph T, Lock P, Young SN, Murphy JM, et al. RIPK1 and RIPK3-induced cell death mode is determined by substrate availability. *Cell Death Differ.* 2014. [DOI](https://doi.org/10.1038/cdd.2014.70) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/24902899/) *(cited as “in revision” in the original)*

<a id="ref-21"></a>21. Farrar MA, Alberol-Ila J, Perlmutter RM. Activation of the Raf-1 kinase cascade by coumermycin-induced dimerization. *Nature.* 1996;383:178–181. [DOI](https://doi.org/10.1038/383178a0) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/8774884/)

<a id="ref-22"></a>22. Wakabayashi J, Zhang Z, Wakabayashi N, Tamura Y, Fukaya M, Kensler TW, et al. The dynamin-related GTPase Drp1 is required for embryonic and brain development in mice. *J Cell Biol.* 2009;186:805–816. [DOI](https://doi.org/10.1083/jcb.200903065) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/19752021/)

<a id="ref-23"></a>23. Ishihara N, Nomura M, Jofuku A, Kato H, Suzuki SO, Masuda K, et al. Mitochondrial fission factor Drp1 is essential for embryonic development and synapse formation in mice. *Nat Cell Biol.* 2009;11:958–966. [DOI](https://doi.org/10.1038/ncb1907) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/19578372/)

<a id="ref-24"></a>24. Murphy JM, Czabotar PE, Hildebrand JM, Lucet IS, Zhang JG, Alvarez-Diaz S, et al. The pseudokinase MLKL mediates necroptosis via a molecular switch mechanism. *Immunity.* 2013;39:443–453. [DOI](https://doi.org/10.1016/j.immuni.2013.06.018) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/24012422/)

<a id="ref-25"></a>25. Vanlangenakker N, Vanden Berghe T, Vandenabeele P. Many stimuli pull the necrotic trigger, an overview. *Cell Death Differ.* 2012;19:75–86. [DOI](https://doi.org/10.1038/cdd.2011.164) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/22075985/)

<a id="ref-26"></a>26. Frank S, Gaume B, Bergmann-Leitner ES, Leitner WW, Robert EG, Catez F, et al. The role of dynamin-related protein 1, a mediator of mitochondrial fission, in apoptosis. *Dev Cell.* 2001;1:515–525. [DOI](https://doi.org/10.1016/s1534-5807(01)00055-7) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/11703942/)

<a id="ref-27"></a>27. Parone PA, James DI, Da Cruz S, Mattenberger Y, Donze O, Barja F, et al. Inhibiting the mitochondrial fission machinery does not prevent Bax/Bak-dependent apoptosis. *Mol Cell Biol.* 2006;26:7397–7408. [DOI](https://doi.org/10.1128/MCB.02282-05) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/17015472/)

<a id="ref-28"></a>28. Bras M, Yuste VJ, Roue G, Barbier S, Sancho P, Virely C, et al. Drp1 mediates caspase-independent type III cell death in normal and leukemic cells. *Mol Cell Biol.* 2007;27:7073–7088. [DOI](https://doi.org/10.1128/MCB.02116-06) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/17682056/)

<a id="ref-29"></a>29. Estaquier J, Arnoult D. Inhibiting Drp1-mediated mitochondrial fission selectively prevents the release of cytochrome c during apoptosis. *Cell Death Differ.* 2007;14:1086–1094. [DOI](https://doi.org/10.1038/sj.cdd.4402107) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/17332775/)

<a id="ref-30"></a>30. Arnoult D, Rismanchi N, Grodet A, Roberts RG, Seeburg DP, Estaquier J, et al. Bax/Bak-dependent release of DDP/TIMM8a promotes Drp1-mediated mitochondrial fission and mitoptosis during programmed cell death. *Curr Biol.* 2005;15:2112–2118. [DOI](https://doi.org/10.1016/j.cub.2005.10.041) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/16332536/)

<a id="ref-31"></a>31. Cassidy-Stone A, Chipuk JE, Ingerman E, Song C, Yoo C, Kuwana T, et al. Chemical inhibition of the mitochondrial division dynamin reveals its role in Bax/Bak-dependent mitochondrial outer membrane permeabilization. *Dev Cell.* 2008;14:193–204. [DOI](https://doi.org/10.1016/j.devcel.2007.11.019) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/18267088/)

<a id="ref-32"></a>32. Tanaka A, Youle RJ. A chemical inhibitor of DRP1 uncouples mitochondrial fission and apoptosis. *Mol Cell.* 2008;29:409–410. [DOI](https://doi.org/10.1016/j.molcel.2008.02.005) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/18313377/)

<a id="ref-33"></a>33. Barbier S, Chatre L, Bras M, Sancho P, Roue G, Virely C, et al. Caspase-independent type III programmed cell death in chronic lymphocytic leukemia: the key role of the F-actin cytoskeleton. *Haematologica.* 2009;94:507–517. [DOI](https://doi.org/10.3324/haematol.13690) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/19278964/)

<a id="ref-34"></a>34. Vince JE, Wong WW, Khan N, Feltham R, Chau D, Ahmed AU, et al. IAP antagonists target cIAP1 to induce TNFα-dependent apoptosis. *Cell.* 2007;131:682–693. [DOI](https://doi.org/10.1016/j.cell.2007.10.037) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/18022363/)

<a id="ref-35"></a>35. Callus BA, Ekert PG, Heraud JE, Jabbour AM, Kotevski A, Vince JE, et al. Cytoplasmic p53 is not required for PUMA-induced apoptosis. *Cell Death Differ.* 2008;15:213–215. [DOI](https://doi.org/10.1038/sj.cdd.4402245) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/17992194/)

## Connections

- [[Necroptosis]] — RIPK3 dimerization kills MEFs through an MLKL-dependent, QVD-insensitive pathway that persists in *Drp1* −/− cells.
- [[RIPK3]] — 4HT-inducible RIPK3-gyrase dimerized by coumermycin triggers both caspase-dependent apoptosis and MLKL-dependent necroptosis.
- [[MLKL]] — required for necroptosis; dominant-active Q343A and phosphomimetic SSEE mutants induce QVD-insensitive death of WT and *Drp1* −/− MEFs.
- [[DRP1]] — mitochondrial fission GTPase whose absence or mdivi-1 inhibition delays apoptosis but does not block necroptosis.
- [[PGAM5]] — proposed upstream activator of DRP1 in the Sun/Wang model; its requirement is questioned, and this study tests DRP1 directly.
- [[Mdivi-1]] — reported DRP1 GTPase inhibitor that fails to increase survival or clonogenicity after RIPK3 dimerization.
- [[Q-VD-OPh]] — pan-caspase inhibitor used to separate caspase-dependent apoptosis from MLKL-dependent necroptosis.
- [[MEF]] — mouse embryonic fibroblast system (WT, *Mlkl* −/−, *Drp1* −/−) used for all viability and clonogenicity assays.

## Linking Summary

- New links added: [[Necroptosis]], [[RIPK3]], [[MLKL]], [[DRP1]], [[PGAM5]], [[Apoptosis]], [[BAX]], [[BAK]], [[Bcl-2 family]], [[Bcl-2]], [[Cytochrome c]], [[Apaf-1]], [[Caspase-9]], [[Caspase-3]], [[Caspase-8]], [[TNFR1]], [[TNFα]], [[NF-κB]], [[FADD]], [[Pyroptosis]], [[Z-VAD-FMK]], [[Necrostatin-1]], [[RIPK1]], [[Smac mimetics]], [[Inhibitor of Apoptosis Proteins]], [[Smac DIABLO]], [[Reactive Oxygen Species]], [[necrosome]], [[Mdivi-1]], [[Q-VD-OPh]], [[MEF]], [[Propidium Iodide]], [[Mitochondrial Fission]]
- Suggested new entity notes created: [[Coumermycin]], [[RIPK3-gyrase]], [[MLKL SSEE]]
- Strong connections to strengthen: [[Necroptosis]] ↔ [[MLKL]], [[Necroptosis]] ↔ [[DRP1]], [[DRP1]] ↔ [[PGAM5]], [[Mdivi-1]] ↔ [[DRP1]]
