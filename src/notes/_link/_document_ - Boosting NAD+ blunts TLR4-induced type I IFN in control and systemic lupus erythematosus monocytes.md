---
title: Boosting NAD+ blunts TLR4-induced type I IFN in control and systemic lupus erythematosus monocytes
description: Wu et al. 2022 (J Clin Invest) — oral nicotinamide riboside in healthy volunteers and in vitro/ex vivo experiments in human monocytes from controls and patients with systemic lupus erythematosus, testing NAD+-dependent suppression of autophagy and TLR4-induced type I IFN (IFN-β) via inosine.
published: 2022-03-01
created: 2026-12-09
updated: 2026-12-13
source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8884917/
author: [Wu Jing, Singh Komudi, Lin Amy, Meadows Allison M, Wu Kaiyuan, Shing Vivian, Bley Maximilian, Hassanzadeh Shahin, Huffstutler Rebecca D, Schmidt Mark S, Blanco Luz P, Tian Rong, Brenner Charles, Pirooznia Mehdi, Kaplan Mariana J, Sack Michael N]
tags: [document, nad-metabolism, nicotinamide-riboside, monocyte, toll-like-receptor, type-i-interferon, systemic-lupus-erythematosus]
---

# Boosting NAD+ blunts TLR4-induced type I IFN in control and systemic lupus erythematosus monocytes

Wu Jing, Singh Komudi, Lin Amy, Meadows Allison M, Wu Kaiyuan, Shing Vivian, Bley Maximilian, Hassanzadeh Shahin, Huffstutler Rebecca D, Schmidt Mark S, Blanco Luz P, Tian Rong, Brenner Charles, Pirooznia Mehdi, Kaplan Mariana J, Sack Michael N. *J Clin Invest*. 2022. DOI: 10.1172/JCI139828 · PMID: 35025762 · PMCID: PMC8884917 · Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8884917/ (Europe PMC fullTextXML, PMC8884917)

## Abstract

### BACKGROUND

Fasting and nicotinamide adenine dinucleotide (NAD+)-boosting compounds, including NAD+ precursor nicotinamide riboside (NR), confer antiinflammatory effects. However, the underlying mechanisms and therapeutic potential are incompletely defined.

### METHODS

We explored the underlying biology in myeloid cells from healthy volunteers following in vivo placebo or nicotinamide riboside (NR) administration and subsequently tested the findings in vitro in monocytes extracted from patients with systemic lupus erythematosus (SLE).

### RESULTS

RNA sequencing (RNA-Seq) of unstimulated and lipopolysaccharide (LPS)-activated monocytes implicated nicotinamide riboside (NR) in the regulation of autophagy and type I interferon (IFN) signaling. In primary monocytes, NR blunted LPS-induced IFN-β production, and genetic or pharmacological disruption of autophagy phenocopied this effect. Given that nicotinamide adenine dinucleotide (NAD+) is a coenzyme in oxidoreductive reactions, metabolomics was performed and identified that NR increased the inosine level. Inosine supplementation similarly blunted autophagy and IFN-β release. Finally, because systemic lupus erythematosus (SLE) exhibits type I IFN dysregulation, we assessed the NR effect on monocytes from patients with SLE and found that NR reduced autophagy and IFN-β release.

### CONCLUSION

We conclude that nicotinamide riboside (NR), in a nicotinamide adenine dinucleotide (NAD+)-dependent manner and in part via inosine signaling, mediated suppression of autophagy and attenuated type I interferon (IFN) in myeloid cells, and we identified NR as a potential adjunct for systemic lupus erythematosus (SLE) management.

## Reader guide (annotation, not part of the source text)

> [!important]
> Plain-language thesis
> Giving people the [[NAD+]] precursor nicotinamide riboside (NR) for 7 days made their blood monocytes release less interferon-β (IFN-β) when challenged in a dish with bacterial lipopolysaccharide (LPS). The same held when NR was added directly to cultured monocytes, including monocytes from people with systemic lupus erythematosus (SLE). The authors propose this happens because higher NAD+ raises inosine, which suppresses autophagy, which in turn reduces IFN-β production. TNF-α release was unchanged — the effect is selective for the type I interferon arm, not a general shutdown of inflammation. This is an ex vivo / in vitro LPS model; it is not evidence that NR improves SLE in patients (see Limitations and the annotations in Discussion).

### The proposed causal chain — and what each link rests on

```mermaid
graph LR
    A["Oral NR<br/>1000 mg/day × 7 d"] --> B["↑ whole-blood NAD+<br/>metabolites (Fig 1B)"]
    B --> C["↑ inosine + PPP / purine<br/>intermediates (Fig 6)"]
    C --> D["↓ autophagy<br/>LC3-II, puncta, flux (Fig 4, 7)"]
    D --> E["↓ TBK1/IRF3 phosphorylation<br/>(Fig 3, 7)"]
    E --> F["↓ IFN-β secretion<br/>TNF-α spared (Fig 3, 8)"]
    G["Blocking NAD+ consumption<br/>PARP or CD38 inhibition (Fig 5)"] --> F
    H["Blocking autophagy<br/>3-MA, nocodazole, siRNA (Fig 4)"] --> F
    I["Methotrexate blocks purine<br/>synthesis → reverses NR (Fig 7)"] -.->|reverses| C
```

Read the arrows as the authors' hypothesis, not settled mechanism: the NAD+→inosine→autophagy ordering is supported by phenocopy experiments (below), sirtuin independence is only single-knockdown-tested (see warning in Results), and inosine was measured in cultured monocytes, not in the trial participants.

### Figure map — what question each figure answers

| Figure | Question it answers | One-line takeaway |
|---|---|---|
| 1 | Did NR actually raise NAD+ in participants, and how was the fasting/refeeding protocol run? | Yes — whole-blood NAD+ metabolites rose in the NR arm (n = 12 vs 9 placebo) |
| 2 | Which genes/pathways does unbiased RNA-seq implicate? | Type I IFN signaling (down) and autophagy (down); SOCS1, a negative regulator, is the exception (up) |
| 3 | Does NR blunt the IFN-β pathway itself, not just transcripts? | Yes — less phospho-TBK1/IRF3, less IFN-β and CXCL10; TNF-α unchanged |
| 4 | Is suppressing autophagy sufficient to explain the IFN-β drop? | Blocking autophagy mimics NR; forcing autophagy back on (verapamil) abolishes NR's effect |
| 5 | Is NAD+ level itself the driver, not some off-target NR effect? | Preventing NAD+ breakdown (rucaparib, apigenin, CD38 siRNA) phenocopies NR |
| 6 | Which metabolites change with NR? | NAD+ intermediates expectedly; purine metabolism (inosine) is the top non-NAD+ hit |
| 7 | Does inosine alone reproduce the NR effect, and is purine synthesis required? | Yes for inosine/hypoxanthine; methotrexate blocks NR's effect |
| 8 | Does any of this hold in vivo and in SLE monocytes? | In vivo NR blunted IFN-β in healthy volunteers; ex vivo NR blunted IFN-β and LC3-II in SLE monocytes at all disease-activity levels |

### Acronyms used in this paper

| Abbreviation | Expansion | Why it matters here |
|---|---|---|
| NAD+ | nicotinamide adenine dinucleotide | Coenzyme consumed by PARPs/CD38 and required by sirtuins; the molecule NR is given to raise |
| NR / NMN | nicotinamide riboside / nicotinamide mononucleotide | Oral NAD+ precursors; NR → NMN → NAD+ via salvage pathway |
| LPS | lipopolysaccharide | Bacterial endotoxin used as a standardized monocyte stimulus in vitro |
| TLR4 → TRIF / MyD88 | Toll-like receptor 4; TRIF = TIR-domain-containing adapter-inducing IFN-β; MyD88 = myeloid differentiation primary-response 88 | LPS signals through TLR4; the TRIF arm (not MyD88) drives TBK1→IRF3→IFN-β and also autophagy |
| TBK1 / IRF3 | TANK-binding kinase 1 / interferon regulatory factor 3 | Kinase and transcription factor that switch on the *IFNB* gene; measured as phospho-TBK1/phospho-IRF3 |
| STAT1 / STAT2 / ISG | signal transducer and activator of transcription 1/2; interferon-stimulated gene | IFN-β acts back on the cell via STAT1/2 to induce ISGs (e.g. *CXCL10*) — a readout that IFN signal actually landed |
| CXCL10 / TNF-α | C-X-C motif chemokine ligand 10 / tumor necrosis factor-α | CXCL10 = type I IFN-responsive readout; TNF-α = specificity control (unchanged by NR) |
| PBMC | peripheral blood mononuclear cell | The mixed blood-cell fraction monocytes are isolated from |
| PPP | pentose phosphate pathway | Produces ribose-5-phosphate (nucleotide building block) and NADPH; its intermediates rose with NR |
| mTORC1 / phospho-S6 | mechanistic target of rapamycin complex 1 / ribosomal protein S6 | Nutrient sensor; inosine raised phospho-S6 (mTORC1 on) while autophagy fell — mTORC1 activation suppresses autophagy |
| PARP / CD38 | poly(ADP-ribose) polymerase / CD38 NADase | Two NAD+-consuming enzyme systems induced by LPS; blocking either raised NAD+ and mimicked NR |
| SLE / SLEDAI | systemic lupus erythematosus / SLE Disease Activity Index | The autoimmune disease tested ex vivo; SLEDAI ≤ 4 = inactive, > 4 = active in this study |
| RNA-seq / DE / PCA | RNA sequencing / differentially expressed / principal component analysis | Unbiased transcript readout; DE = genes differing between arms; PCA shows NR and feeding state dominate expression differences |
| LC3-I → LC3-II / flux | microtubule-associated protein light chain 3, lipidated form | LC3-II on autophagosome membranes is the standard autophagy marker; "flux" = autophagy throughput, requiring a chloroquine comparison (below) |
| 3-MA / siRNA | 3-methyladenine / small interfering RNA | 3-MA blocks autophagosome formation pharmacologically; siRNA knockdown removes one autophagy gene (ULK1, ATG3, ATG5) at a time |
| OPLS-DA / VIP | orthogonal partial least squares discriminant analysis / variable importance in projection | Metabolomics statistics; VIP > 1.5 flags metabolites best separating NR from vehicle |
| ELISA / LC-MS | enzyme-linked immunosorbent assay / liquid chromatography–mass spectrometry | ELISA measures secreted IFN-β/TNF-α in supernatant; LC-MS measures NAD+ metabolites and small molecules |
| qPCR / RT-PCR | quantitative / reverse-transcription PCR | qPCR validates RNA-seq hits gene-by-gene (*IFNB*, *CXCL10*, autophagy genes) |
| NHLBI / NIAMS | National Heart, Lung, and Blood Institute / National Institute of Arthritis and Musculoskeletal and Skin Diseases | NIH institutes running the trial (NCT02812238) and the SLE cohort (NCT00001372) |

### Concepts that are easy to misread

- **"Phenocopy" logic.** If blocking X (autophagy, PARP, CD38) produces the same result as NR, and re-activating X (verapamil) removes NR's effect, X is placed on the causal path. Phenocopy shows sufficiency/necessity in this assay — it does not prove NR acts *only* through X.
- **Phosphorylation, not abundance.** Total TBK1/IRF3/STAT2 were unchanged; only their phosphorylated (switched-on) forms fell. NR dampens signalling activity, it does not delete the proteins.
- **Autophagic flux vs a static LC3-II snapshot.** LC3-II can rise because more autophagosomes form *or* because they fail to be degraded. The chloroquine experiment (Fig 4E) distinguishes these: it measures how much LC3-II accumulates when degradation is blocked.
- **Why TNF-α sparing matters.** TNF-α is also LPS-induced but via the MyD88/NF-κB arm. Its preservation argues NR selectively blunts the TRIF→TBK1→IRF3→IFN-β arm rather than sedating the cell globally — and it is the paper's key specificity control throughout.
- **Why the fasting/refeeding design?** The group's prior work showed refeeding is proinflammatory and fasting itself raises NAD+. Sampling 3 h after a fixed meal, and analysing NR-exclusive genes (Fig 1C), was their attempt to separate the NR effect from the fasting effect.
- **Why LPS in a dish, and why SLE?** LPS gives a reproducible TLR4/TRIF stimulus monocytes cannot be given in vivo; SLE is the motivating disease because it carries a chronic type I IFN gene signature. Note the model tests IFN-β from monocytes — the dominant SLE IFN-α sources (plasmacytoid dendritic cells via TLR7/9, cGAS–STING) are not assayed here (see Limitations annotation).

> [!note]
> Post-publication annotation (09_Dec_2026; not part of the source text) — follow-up trial NCT06032923.
> The in vivo SLE study called for in the Limitations is now running: NHLBI phase 1/2, double-blind, placebo-controlled, female SLE with SLEDAI-2K 0–14, target n = 78, NR (Niagen) vs. placebo for 12 weeks. Primary endpoint is monocyte IFN-β secretion at baseline vs. post-supplementation. Exploratory measures add neutrophils, ¹³C-glucose/¹³C-glutamine flux, mitochondrial respiration, RNA-seq with chromatin analysis, whole-blood [[NAD+]], and endothelial function. Status at registry update 2026-12-04: recruiting, no results posted; data collection targeted 01/2027, primary completion 2028-08-01.

### TRIAL REGISTRATION

ClinicalTrials.gov registration numbers NCT02812238, NCT00001846, and NCT00001372.

### FUNDING

This work was supported by the NHLBI and NIAMS Intramural Research divisions.

Keywords: Inflammation, Metabolism

Keywords: Autophagy, Cytokines, Innate immunity

## Introduction


Caloric restriction, intermittent fasting, time-restricted feeding, and fasting mimetic diets confer immunomodulatory effects, including amelioration of inflammatory diseases ([[#^ref-1|1]]–[[#^ref-6|6]]) and blunting of the NOD-, LRR- and pyrin domain-containing protein 3 (NLRP3) inflammasome, circulating cytokines, and acute-phase reactant levels ([[#^ref-7|7]]–[[#^ref-9|9]]). In contrast, obesity predisposes to enhanced inflammation ([[#^ref-10|10]],[[#^ref-11|11]]). Diet-linked mediators of nutrient load–dependent immunomodulation include fasting-induced ketogenesis ([[#^ref-1|1]],[[#^ref-12|12]]), feeding and obesity-associated endotoxemia ([[#^ref-13|13]],[[#^ref-14|14]]), and a role for acute dietary changes on the gut microbiome in modulating levels of fatty and bile acid mediators of inflammation ([[#^ref-15|15]]). Additionally, caloric restriction promotes homing of leukocytes to the bone marrow ([[#^ref-16|16]]). Despite these observations, the direct roles of caloric load on circulating immune cell homeostasis and activation are not well explored ([[#^ref-17|17]]).

To characterize the effects of restrictive dietary interventions, we employed an acute model of 24-hour fasting compared with 3 hours of refeeding in healthy volunteers to explore effects on circulating immune cell function. Fasting blunted the NOD-, LRR- and pyrin domain-containing protein 3 (NLRP3) inflammasome, and refeeding independently primed and activated this sterile inflammatory program ([[#^ref-18|18]]). In a subsequent study in steroid-naive individuals with asthma, these findings were validated and additionally showed that fasting and refeeding had modulatory effects on CD4+ effector T cells and on respiratory epithelial cell inflammation ([[#^ref-19|19]]). Furthermore, the fasting effect on CD4+ T cells was mediated, in part, via transcriptional regulatory control ([[#^ref-20|20]]). In the initial healthy volunteer study, the nicotinamide adenine dinucleotide (NAD+) precursor nicotinamide riboside (NR; ref. [[#^ref-21|21]]) similarly blunted the NLRP3 inflammasome in isolated human peripheral blood mononuclear cells (PBMCs) and macrophages ([[#^ref-18|18]]). Furthermore, nicotinamide mononucleotide (NMN), a biosynthetic intermediate in the same NAD+ salvage pathway, suppressed gene signatures of age-associated adipose tissue inflammation in mice ([[#^ref-22|22]]), and NR reduced neuroinflammation in a murine model of Alzheimer’s disease ([[#^ref-23|23]]), depressed inflammatory cytokines in older men in a placebo-controlled trial ([[#^ref-24|24]]), and reduced inflammation in circulating PBMCs in patients with heart failure ([[#^ref-25|25]]). Moreover, coronavirus infection was recently shown to induce an interferon (IFN) response that depressed cellular NAD+ in a manner that was opposed by supporting NAD+ status ([[#^ref-26|26]]). These findings and the potential use of NAD+ booster NR as a therapeutic supplement support further study into the regulatory mechanisms underpinning the NR effect on immune cells.

Activated innate immune cells, in particular circulating monocytes and tissue macrophages, are first responders in pathogen clearance through a range of actions that ultimately resolve inflammation and support tissue homeostasis. Given these emerging findings, we proposed that employing unbiased strategies to explore the effect of nicotinamide riboside (NR) on monocytes would be a useful approach to begin to understand the broader roles of nicotinamide adenine dinucleotide (NAD+) supplementation on circulating innate immune cell function. Because refeeding is proinflammatory ([[#^ref-18|18]],[[#^ref-19|19]]) and overfeeding disrupts hepatic NAD+ metabolism ([[#^ref-27|27]]), we focused this study on exploring the antiinflammatory effects of NR in monocytes extracted from study participants in the refed state.

Here, we (a) performed a double-blinded, placebo-controlled study to explore the effect of nicotinamide riboside (NR) supplementation in healthy volunteers; (b) generated RNA sequencing (RNA-Seq) libraries to study transcript changes in monocytes extracted from volunteers administered the placebo or NR; (c) employed bioinformatic pathway enrichment analysis, which uncovered that NR modulated autophagy in naive and lipopolysaccharide (LPS)-activated monocytes and blunted LPS-induced type I interferon (IFN) signaling in activated monocytes; (d) used biochemical, pharmacological, and genetic manipulation studies to functionally confirm the role of nicotinamide adenine dinucleotide (NAD+) in regulating autophagy and type I IFN effects; (e) employed metabolomic analysis to identify that NR increased levels of pentose-phosphate pathway (PPP) and purine biosynthetic intermediates; (f) functionally validated that the purine intermediate, inosine, blunted autophagy and type I IFN secretion; and (g) identified that these effects of NR were operational in modulating autophagy and the type I IFN pathway in monocytes from individuals with systemic lupus erythematosus (SLE).

## Results


### NR supplementation modifies gene expression patterns in naive and activated monocytes.


Monocytes isolated from individuals consuming the placebo or nicotinamide riboside (NR) were used to extract RNA and to prepare RNA sequencing (RNA-Seq) libraries (Figure 1A and Supplemental Figure 1A). The basal characteristics and complete blood cell counts of the healthy volunteers are shown in Supplemental Tables 1 and 2 (supplemental material available online with this article; https://doi.org/10.1172/JCI139828DS1). Fasting insulin levels were less than 50% of the insulin level 3 hours after the fixed caloric meal in this young, healthy cohort, supporting the integrity of the fast (Supplemental Figure 1B). The levels of nicotinamide adenine dinucleotide (NAD+) metabolites ([[#^ref-28|28]]) were uniformly elevated in whole blood from the NR versus placebo group, confirming study compliance (Figure 1B). The pipeline used to analyze the FASTA files from RNA-Seq is illustrated in Supplemental Figure 1C. The study design included isolation of monocytes from the NR and placebo group participants at the end of the 24-hour fast and 3 hours after refeeding to enable analysis of the effect of NR in the fasted and refed states (Figure 1A). The isolated naive monocytes and lipopolysaccharide (LPS)-stimulated monocytes (activated) from both caloric-load states were employed for RNA-Seq analysis. These RNA-Seq databases are accessible in NCBI’s Gene Expression Omnibus (GEO GSE192536). Differentially expressed (DE) genes showed NR-responsive genes in naive and activated monocytes under both caloric-load conditions (Supplemental Figure 2, A and D). Similarly, DE genes from refed versus fasted comparisons showed nutrient load–dependent gene expression change (Supplemental Figure 2, B, C, E, and F). Furthermore, principal component analysis (PCA) plots of the DE genes showed that NR supplementation and nutrient load were the principal components driving gene expression changes, irrespective of monocyte activation status (Supplemental Figure 2, G–L).

**Figure 1 Study design and NAD+ metabolome in study participants.(A) The clinical protocol depicted in the horizontal bar shows volunteers consuming NR or placebo for 7 days followed by 24-hour fasting and 3 hours of refeeding. The syringe symbol depicts blood draw time points for monocyte isolation and RNA-Seq. (B) Elevation of the whole-blood NAD+ metabolome following oral NR in participants measured by liquid chromatography-mass spectrometry (LC-MS) (n = 9 placebo and n = 12 NR). Data analyzed by unpaired 2-tailed Student’s t test. *P < 0.05; **P < 0.01; and ****P < 0.0001. (C) Flowchart showing fasting and refeeding placebo versus NR data sets used to identify NR-modulated genes specifically affected during refeeding. The 414 NR-exclusive DE genes were subjected to pathway enrichment and geneMANIA analysis. NAD, nicotinamide adenine dinucleotide; NAAD, nicotinic acid adenine dinucleotide; ADPR, ADP ribosyl metabolite; Me-4-Py, N-methyl-4-pyridone-5-carboxamide.**

![Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6ef/8884917/6379d2736de4/jci-132-139828-g079.jpg)


Figure 1Study design and NAD+ metabolome in study participants.(A) The clinical protocol depicted in the horizontal bar shows volunteers consuming NR or placebo for 7 days followed by 24-hour fasting and 3 hours of refeeding. The syringe symbol depicts blood draw time points for monocyte isolation and RNA-Seq. (B) Elevation of the whole-blood NAD+ metabolome following oral NR in participants measured by liquid chromatography-mass spectrometry (LC-MS) (n = 9 placebo and n = 12 NR). Data analyzed by unpaired 2-tailed Student’s t test. *P < 0.05; **P < 0.01; and ****P < 0.0001. (C) Flowchart showing fasting and refeeding placebo versus NR data sets used to identify NR-modulated genes specifically affected during refeeding. The 414 NR-exclusive DE genes were subjected to pathway enrichment and geneMANIA analysis. NAD, nicotinamide adenine dinucleotide; NAAD, nicotinic acid adenine dinucleotide; ADPR, ADP ribosyl metabolite; Me-4-Py, N-methyl-4-pyridone-5-carboxamide.

To dissociate the overlap of fasting and nicotinamide riboside (NR) effects on nicotinamide adenine dinucleotide (NAD+), we exclusively focused on the role of NR on immunometabolism by investigating naive and activated monocytes extracted from the refed groups. Interestingly, pathway enrichment analysis of the differentially expressed (DE) genes from the naive monocyte comparison between the placebo and NR groups revealed significant enrichment in lysosome-, vacuole-, or secretory granule–related processes and autophagy (Supplemental Figure 2M). Concomitantly, the DE genes in lipopolysaccharide (LPS)-activated monocyte comparisons revealed enrichment in several interferon (IFN) signaling pathways, including IFN-γ and type I IFN signaling, and in transcripts encoding autophagy mediators (Supplemental Figure 2N).

To specifically uncover nicotinamide riboside (NR)-regulated genes in refeeding, differentially expressed (DE) genes from comparison of the NR and placebo groups after refeeding were overlaid with DE genes from the same comparison under fasted conditions in activated monocytes. This approach is schematized in Figure 1C. The pathway enrichment analysis of this filtered DE gene list revealed significant enrichment of type I interferon (IFN) signaling (Figure 2A). Overlaying the fold-change information after GeneMANIA analysis revealed that most of these type I IFN–linked transcripts were downregulated by NR with the exception of SOCS 1, a known negative regulator of type I IFN signaling, that was upregulated (Figure 2B). Subsequent bioinformatic analysis supported the hypothesis that NR reduced type I IFN signaling in activated monocytes (Figure 2C), and quantitative PCR (qPCR) validation studies supported that NR diminished transcript levels of the type I IFN–simulated genes in activated monocytes (Figure 2D).

**Figure 2 Bioinformatic characterization of RNA-Seq data.(A) Pathway enrichment results showing top 10 DE gene pathways modulated by NR in response to LPS stimulation. The x axis represents negative log10-transformed q values where bar plot color is scaled to transformed q values. (B) Volcano plot showing all the genes from the refed placebo versus NR comparison after LPS activation. The statistically significant type I IFN genes are highlighted in red circles and labeled. (C) GeneMANIA consolidated pathway network analysis shows IFN pathway genes (circular nodes) connected to the indicated pathway hubs (diamond-shaped node). The fold-change information is overlaid on this network. NR-linked downregulated genes are represented as blue nodes and the upregulated genes as red nodes. (D) Quantitative RT-PCR analysis of type 1 IFN pathway–related genes in monocytes from healthy volunteers taking a placebo or NR for 7 days (n = 7–8 individuals/group). Data were normalized to 18S rRNA and are represented as mean ± SEM. *P < 0.05. Unpaired 2-tailed Student’s t test.**

![Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6ef/8884917/839bde008afa/jci-132-139828-g080.jpg)


Figure 2Bioinformatic characterization of RNA-Seq data.(A) Pathway enrichment results showing top 10 DE gene pathways modulated by NR in response to LPS stimulation. The x axis represents negative log10-transformed q values where bar plot color is scaled to transformed q values. (B) Volcano plot showing all the genes from the refed placebo versus NR comparison after LPS activation. The statistically significant type I IFN genes are highlighted in red circles and labeled. (C) GeneMANIA consolidated pathway network analysis shows IFN pathway genes (circular nodes) connected to the indicated pathway hubs (diamond-shaped node). The fold-change information is overlaid on this network. NR-linked downregulated genes are represented as blue nodes and the upregulated genes as red nodes. (D) Quantitative RT-PCR analysis of type 1 IFN pathway–related genes in monocytes from healthy volunteers taking a placebo or NR for 7 days (n = 7–8 individuals/group). Data were normalized to 18S rRNA and are represented as mean ± SEM. *P < 0.05. Unpaired 2-tailed Student’s t test.

### NR blunts monocytic type 1 IFN signaling and IFN-β production.


To determine whether nicotinamide riboside (NR) modulates type I interferon (IFN) signaling, monocytes isolated from healthy volunteers were cultured in the presence or absence of NR in response to lipopolysaccharide (LPS) ([[#^ref-29|29]]). Firstly, the temporal effect of acute LPS administration on the transcript levels of IFN-β was assessed. NR blunted IFN-β expression at 30, 60, and 90 minutes of LPS exposure (Figure 3A). Next, to examine whether NR regulated IFN-β pathway activation, Western blotting was performed to assess phosphorylation and activation of the LPS-activated kinase tank-binding kinase 1 (TBK1) and the downstream transcription factor interferon regulatory factor 3 (IRF3) (IFN regulatory factor 3; ref. [[#^ref-6|6]]), which then directly transactivates the IFN-β promoter locus. After 90 minutes of LPS, there were no changes in the steady-state levels of TBK1, although its phosphorylation/activation was attenuated by NR (Figure 3, B and C). In parallel, the steady-state levels of IRF3 were also unchanged, whereas NR reduced the phosphorylation of IRF3 (Figure 3, B and C). To evaluate whether NR modulated secretion of IFN-β, the levels of this cytokine were assayed 8 hours after monocytic exposure to LPS. In parallel with the NR effects on type I IFN signaling, IFN-β levels were significantly reduced by NR (Figure 3D). In contrast, in response to LPS, the levels of TNF-α secretion were similar irrespective of NR exposure (Figure 3E). Furthermore, IFN-β stimulation led to phosphorylation and activation of signal transducer and activator of transcription 1 (STAT1) and/or signal transducer and activator of transcription 2 (STAT2) that control gene expression of a different set of IFN stimulatory genes (ISGs). In monocytes exposed to NR, the extent of STAT2 phosphorylation was significantly attenuated (Figure 3, F and G). To further validate the effect of NR on this pathway, we assayed the transcript levels and secretion of a type I IFN–responsive chemokine, C-X-C motif chemokine ligand 10 (CXCL10). Here too, NR reduced CXCL10 transcript levels (Figure 3H) and chemokine secretion (Figure 3I).

**Figure 3 NR administration to human monocytes suppresses LPS-mediated type 1 IFN signaling.(A) IFNB mRNA level in monocytes was measured by RT-PCR at 30, 60, and 90 minutes after LPS stimulation (n = 2–4 replicates). (B) Representative immunoblot of phospho-TBK1 and phospho-IRF3 levels in human monocytes preincubated overnight with vehicle or NR (0.5 mM) followed by LPS stimulation (10 ng/mL for 90 minutes). (C) Quantification of phospho-TBK1 or phospho-IRF3 level in vehicle- or NR-incubated monocytes normalized to total TBK1 or IRF3 levels (n = 3–4 replicates from 3 experiments). (D) LPS-stimulated (10 ng/mL for 8 hours) IFN-β production measured by ELISA from human monocytes incubated with vehicle or NR (0.5 mM) for 24 hours (n = 5 replicates/treatment; representative results from 3 experiments). (E) TNF-α production measured by ELISA from human monocytes incubated with vehicle or NR for 16 hours (n = 5 replicates/treatment). (F) Representative immunoblot of phospho-STAT2 and phospho-STAT1 levels in human monocytes preincubated overnight with vehicle or NR followed by LPS stimulation. (G) Quantification of phospho-STAT2 or phospho-STAT1 level in vehicle- or NR-incubated monocytes normalized to total STAT2 or STAT1 level (n = 5–6 replicates from 3 experiments). (H) CXCL10 mRNA level was measured by RT-PCR at different time points upon LPS stimulation. (I) CXCL10 production was measured by ELISA from human monocytes incubated with vehicle or NR for 24 hours (n = 6 replicates/treatment; representative results from 3 experiments). Data were analyzed by unpaired 2-tailed Student’s t test. All data are represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001; ****P < 0.0001.**

![Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6ef/8884917/f43cf0e6f93e/jci-132-139828-g081.jpg)


Figure 3NR administration to human monocytes suppresses LPS-mediated type 1 IFN signaling.(A) IFNB mRNA level in monocytes was measured by RT-PCR at 30, 60, and 90 minutes after LPS stimulation (n = 2–4 replicates). (B) Representative immunoblot of phospho-TBK1 and phospho-IRF3 levels in human monocytes preincubated overnight with vehicle or NR (0.5 mM) followed by LPS stimulation (10 ng/mL for 90 minutes). (C) Quantification of phospho-TBK1 or phospho-IRF3 level in vehicle- or NR-incubated monocytes normalized to total TBK1 or IRF3 levels (n = 3–4 replicates from 3 experiments). (D) LPS-stimulated (10 ng/mL for 8 hours) IFN-β production measured by ELISA from human monocytes incubated with vehicle or NR (0.5 mM) for 24 hours (n = 5 replicates/treatment; representative results from 3 experiments). (E) TNF-α production measured by ELISA from human monocytes incubated with vehicle or NR for 16 hours (n = 5 replicates/treatment). (F) Representative immunoblot of phospho-STAT2 and phospho-STAT1 levels in human monocytes preincubated overnight with vehicle or NR followed by LPS stimulation. (G) Quantification of phospho-STAT2 or phospho-STAT1 level in vehicle- or NR-incubated monocytes normalized to total STAT2 or STAT1 level (n = 5–6 replicates from 3 experiments). (H) CXCL10 mRNA level was measured by RT-PCR at different time points upon LPS stimulation. (I) CXCL10 production was measured by ELISA from human monocytes incubated with vehicle or NR for 24 hours (n = 6 replicates/treatment; representative results from 3 experiments). Data were analyzed by unpaired 2-tailed Student’s t test. All data are represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001; ****P < 0.0001.

### Disruption of autophagy phenocopies the ameliorative effect of NR on type 1 IFN.


> [!tip]
> How to read this section (annotation)
> "Phenocopy" = blocking autophagy by an unrelated method (3-MA, nocodazole, or siRNA against ULK1/ATG3/ATG5) reproduces NR's IFN-β reduction. Two details carry the logic: (1) 3-MA/nocodazole lower IFN-β equally with or without NR — if NR acted through a separate route, effects should add; non-additivity suggests a shared path. (2) Verapamil, which forces autophagy back on, abolishes NR's effect — autophagy suppression appears necessary. ATG5 knockdown is the exception (NR adds nothing further), consistent with ATG5 being the non-bypassable core of macroautophagy. Caveat, noted in Discussion: these tools are non-specific, and autophagy more often *restrains* IFN by clearing cytosolic nucleic acids — direction here may be LPS/monocyte-specific.

In addition to modulating type I interferon (IFN) signaling, nicotinamide riboside (NR) also affected autophagy and autophagy-utilizing processes in naive and lipopolysaccharide (LPS)-activated monocytes (Supplemental Tables 3 and 4 and Supplemental Figure 2M). A heatmap of curated genes encoding autophagy pathway factors from activated monocytes extracted from the placebo and NR-supplemented groups showed that NR had a profound effect on reducing these transcript levels, with the exception of vimentin (VIM), which is known to be a negative regulator of autophagy through the sequestration of beclin-1 (ref. [[#^ref-30|30]] and Figure 4A). quantitative polymerase chain reaction (qPCR) analysis of the study participants’ mRNA validated that the transcript levels of numerous autophagy-linked genes were blunted by NR supplementation in vivo (Figure 4B). Furthermore, the incubation of primary monocytes with NR blunted lipidation of LC3-II (Figure 4C), where the cytoskeletal protein vinculin was employed as a loading control. In parallel, LPS-induced LC3 punctae as measured by super-resolution immunofluorescent microscopy were similarly blunted by NR (Figure 4D). This reduction of autophagosome assembly by NR was confirmed by the temporal measurement of LC3-II accumulation in response to chloroquine administration comparing vehicle or NR-supplemented monocytes in response to LPS (Figure 4E). To directly assess whether the disruption of autophagy blunted LPS-induced type I IFN signaling, pharmacological and genetic modulation of autophagy was performed in primary human monocytes. Interestingly, pharmacological blunting of autophagosome assembly by 3-MA or the disruption of autolysosome formation by nocodazole blunted IFN-β secretion to a similar degree in the vehicle control and NR-supplemented monocytes, whereas the effect of NR in blunting type I IFN production was maintained despite the inhibition of autolysosomal acidification by chloroquine (Figure 4F). In parallel, small interfering RNA (siRNA) targeting resulted in the robust reduction in ULK1, ATG3, and ATG5 transcript levels (Supplemental Figure 3A) in parallel with the blunting of IFN-β production in response to LPS. An ameliorative effect of NR in reducing IFN-β production was not uniform; rather, it had an additive effect after ULK1 and ATG3 knockdown but not in response to the depletion of ATG5 (Figure 4G). The abolishment of the NR effect after ATG5 knockdown may reflect the central role of ATG5 in macroautophagy ([[#^ref-31|31]]) and its essential mediator role in type I IFN production in plasmacytoid dendritic cells (DCs) ([[#^ref-32|32]]). Conversely, administration of verapamil, a nonimmunomodulatory activator of autophagy ([[#^ref-33|33]]), abolished the ability of NR to blunt autophagy and IFN-β production (Figure 4, H and I).

> [!note]
> Annotation (not part of the source text) — verapamil vs spermidine as the autophagy-reactivation test.
> This experiment is the paper's necessity test: forcing autophagy back on should remove NR's effect if autophagy suppression mediates it. Its strength depends on the activator's specificity, and verapamil alone is a single, pharmacologically loaded tool.
> - **Verapamil (used here, 50 µM overnight):** an L-type Ca²⁺-channel blocker (also a P-glycoprotein inhibitor) that induces autophagy via reduced cytosolic Ca²⁺, independently of mTORC1. The dose is well above therapeutic plasma concentrations (~0.1–1 µM); Ca²⁺-channel blockade and P-gp inhibition can themselves alter monocyte activation, inflammasome signalling and drug efflux, so the paper's label "nonimmunomodulatory" (ref 33) is dose-contested. Tier 4 (in vitro) for autophagy induction.
> - **Spermidine (not used here):** an endogenous polyamine and caloric-restriction mimetic that induces autophagy mTORC1-independently by inhibiting the acetyltransferase EP300 (deacetylation of ATG proteins) and via eIF5A hypusination promoting TFEB translation; typical in vitro dose 5–10 µM. Its autophagy dependence has genetic support absent for verapamil: spermidine's longevity/autophagy effects are abolished by *atg* knockout or knockdown in yeast, nematodes and flies (Eisenberg et al., *Nat Cell Biol* 2009, ref 61). Confounds: broad translational effects via hypusination, catabolism to H₂O₂/acrolein at high doses, and reported direct anti-inflammatory activity in macrophages — requires a spermidine-alone arm and the TNF-α readout.
> - **Why add spermidine:** two mechanistically unrelated activators (Ca²⁺-channel blockade vs EP300/hypusination) both reversing NR would exclude a shared off-target explanation. Spermidine also discriminates mechanism: because it bypasses mTORC1, reversal with phospho-S6 remaining high would place autophagy suppression downstream of mTORC1 (consistent with the NR → inosine → mTORC1 model, Fig 7); non-reversal would suggest verapamil's effect is Ca²⁺-specific rather than autophagy-specific.
> - **Methotrexate link (Discussion):** the paper suggests methotrexate's reversal of NR (Fig 7H/I) may involve reduced polyamine production, since spermidine triggers autophagy — but this is directionally awkward (polyamine depletion would predict *less* autophagy, yet MTX increased it) and untested. Spermidine add-back ± methotrexate would test it: restoration of NR's suppression despite MTX would support the polyamine route; non-restoration would leave purine-synthesis inhibition as the operative explanation.
> Proposed readout set mirrors Fig 4H: LC3-II ± chloroquine (flux), p62, phospho-S6, IFN-β secretion with TNF-α as specificity control.

**Figure 4 NR-regulated autophagy controls monocytic IFN-β production.(A) Autophagy DE gene heatmap comparing LPS-activated placebo and NR-supplemented groups. (B) qRT-PCR analysis of monocytic autophagy-related genes from placebo and NR-supplemented groups (n = 8 individuals/group). (C) Representative immunoblot and quantification of LC3 (I and II) in monocytes preincubated overnight with vehicle or NR followed by LPS stimulation (10 ng/mL for 2 hours). (n = 6, 3 experiments). (D) Representative confocal images showing LC3 puncta (green) and Lamp1 puncta (red) in monocytes preincubated overnight with vehicle or NR followed by LPS stimulation. Arrows indicate cytoplasmic LC3 puncta. Scale bar: 2 μM. Quantification of total number and area of LC3 puncta in vehicle- or NR-incubated monocytes (n = 14 cells/group). (E) Representative immunoblot of LC3-II accumulation in response to chloroquine comparing vehicle or NR-supplemented monocytes in response to LPS and quantification of autophagic flux (n = 8, 4 experiments). (F) LPS-stimulated (10 ng/mL for 6 hours) IFN-β production from monocytes preincubated with autophagosome inhibitors (3-MA or nocodazole) or lysosome inhibitor chloroquine (CQ) in combination with vehicle or NR for 16 hours (representative results from 3 experiments). (G) IFN-β production measured by ELISA from monocytes transfected with control siRNA or siRNAs against multiple autophagy genes (representative results from 3 experiments). (H) IFN-β production in monocytes preincubated overnight with vehicle or NR or NR + VH (autophagy activator) followed by LPS stimulation (representative results from 3 experiments). (I) Representative immunoblot and quantification of LC3-II in human monocytes pretreated with vehicle or NR or NR + VH overnight followed by LPS stimulation. (n = 4–6, 3 experiments). Data analyzed using unpaired 2-tailed Student’s t test (B, D and E) or 1-way ANOVA followed by Dunnett’s multiple-comparison test (C and I) or 2-way ANOVA followed by Tukey’s multiple-comparison test (F to H). All data represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001; ****P < 0.0001.**

![Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6ef/8884917/0d1e48e4badc/jci-132-139828-g082.jpg)


Figure 4NR-regulated autophagy controls monocytic IFN-β production.(A) Autophagy DE gene heatmap comparing LPS-activated placebo and NR-supplemented groups. (B) qRT-PCR analysis of monocytic autophagy-related genes from placebo and NR-supplemented groups (n = 8 individuals/group). (C) Representative immunoblot and quantification of LC3 (I and II) in monocytes preincubated overnight with vehicle or NR followed by LPS stimulation (10 ng/mL for 2 hours). (n = 6, 3 experiments). (D) Representative confocal images showing LC3 puncta (green) and Lamp1 puncta (red) in monocytes preincubated overnight with vehicle or NR followed by LPS stimulation. Arrows indicate cytoplasmic LC3 puncta. Scale bar: 2 μM. Quantification of total number and area of LC3 puncta in vehicle- or NR-incubated monocytes (n = 14 cells/group). (E) Representative immunoblot of LC3-II accumulation in response to chloroquine comparing vehicle or NR-supplemented monocytes in response to LPS and quantification of autophagic flux (n = 8, 4 experiments). (F) LPS-stimulated (10 ng/mL for 6 hours) IFN-β production from monocytes preincubated with autophagosome inhibitors (3-MA or nocodazole) or lysosome inhibitor chloroquine (CQ) in combination with vehicle or NR for 16 hours (representative results from 3 experiments). (G) IFN-β production measured by ELISA from monocytes transfected with control siRNA or siRNAs against multiple autophagy genes (representative results from 3 experiments). (H) IFN-β production in monocytes preincubated overnight with vehicle or NR or NR + VH (autophagy activator) followed by LPS stimulation (representative results from 3 experiments). (I) Representative immunoblot and quantification of LC3-II in human monocytes pretreated with vehicle or NR or NR + VH overnight followed by LPS stimulation. (n = 4–6, 3 experiments). Data analyzed using unpaired 2-tailed Student’s t test (B, D and E) or 1-way ANOVA followed by Dunnett’s multiple-comparison test (C and I) or 2-way ANOVA followed by Tukey’s multiple-comparison test (F to H). All data represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001; ****P < 0.0001.

### NR-mediated suppression of type I IFN is NAD+ level dependent.


The autophagy and immunomodulatory effects of nicotinamide riboside (NR) could be in part due to its capacity to generate nicotinamide adenine dinucleotide (NAD+) that could offset bioenergetic and redox stressors that would increase NAD+ demand in the context of monocyte or macrophage activation ([[#^ref-34|34]],[[#^ref-35|35]]). To begin to evaluate this, we assessed the transcript levels of the NAD+-consuming family of poly ADP ribose polymerase (PARP) enzymes and of the lymphocyte differentiation antigen and NADase CD38 in primary human monocytes after lipopolysaccharide (LPS) administration. Within 2 hours of LPS exposure, the CD38 transcript level was significantly increased, and at 4 hours the levels of numerous transcripts encoding PARP enzymes were similarly induced with the further elevation of CD38 transcript levels (Supplemental Figure 3B). Interestingly, these are the precise PARP genes upregulated by the pattern recognition system and interferon (IFN) signaling evident in response to coronavirus infection ([[#^ref-26|26]]). Next, NAD+ levels were manipulated using a broad PARP inhibitor (rucaparib) and a pharmacological inhibitor of CD38 (apigenin). The impact of these compounds on autophagy and LPS-induced IFN-β secretion was assessed. Both inhibition of NAD+ consumption and breakdown paralleled the effect of NR in blunting autophagy (Figure 5, A and B) and IFN-β secretion (Figure 5C). Furthermore, to validate the role of NAD+ levels in type I IFN signaling, CD38 was depleted using small interfering RNA (siRNA) in primary human monocytes. The extent of knockdown was robust, with an approximately 80% reduction in its transcript level (Figure 5D). Interestingly, depletion of CD38 is known to blunt autophagy during LPS-induced liver injury ([[#^ref-36|36]]), and here we showed that its knockdown similarly reduced transcript levels of IFN-β (Figure 5D) and blunted LPS-simulated monocytic IFN-β secretion (Figure 5E) as well as genes encoding interferon-stimulated genes (ISGs) (Figure 5F).

**Figure 5 Interventions to increase NAD+ levels reduce autophagy and monocytic IFN-β production.(A) Representative immunoblot of LC3 (I and II) and Lamp1 in human monocytes preincubated with vehicle or NR and PARP inhibitor rucaparib (Ruc) (10 μM) or CD38 inhibitor apigenin (Api) (20 μM). (B) Quantification of LC3-II level in vehicle-, NR-, Ruc-, or Api-treated monocytes normalized to loading controls (n = 6, 3 experiments). (C) IFN-β production induced by LPS (10 ng/mL for 8 hours) was measured by ELISA from monocytes treated with Ruc or Api for 8 hours (representative results from 3 experiments). (D) Relative mRNA expression of CD38 and IFNB from monocytes transfected with either control siRNA or CD38 siRNA (n = 3–4 replicates/treatment). (E) IFN-β production was measured by ELISA from monocytes transfected with either control siRNA or CD38 siRNA (representative results from 3 experiments). (F) Relative mRNA expression of ISGs from monocytes transfected with either control siRNA or CD38 siRNA (n = 4 replicates/treatment). Data analyzed using 1-way ANOVA followed by Dunnett’s multiple-comparison test (B and C) or unpaired 2-tailed Student’s t test (D–F). All data represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001; ****P < 0.0001.**

![Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6ef/8884917/4d3b44665515/jci-132-139828-g083.jpg)


Figure 5Interventions to increase NAD+ levels reduce autophagy and monocytic IFN-β production.(A) Representative immunoblot of LC3 (I and II) and Lamp1 in human monocytes preincubated with vehicle or NR and PARP inhibitor rucaparib (Ruc) (10 μM) or CD38 inhibitor apigenin (Api) (20 μM). (B) Quantification of LC3-II level in vehicle-, NR-, Ruc-, or Api-treated monocytes normalized to loading controls (n = 6, 3 experiments). (C) IFN-β production induced by LPS (10 ng/mL for 8 hours) was measured by ELISA from monocytes treated with Ruc or Api for 8 hours (representative results from 3 experiments). (D) Relative mRNA expression of CD38 and IFNB from monocytes transfected with either control siRNA or CD38 siRNA (n = 3–4 replicates/treatment). (E) IFN-β production was measured by ELISA from monocytes transfected with either control siRNA or CD38 siRNA (representative results from 3 experiments). (F) Relative mRNA expression of ISGs from monocytes transfected with either control siRNA or CD38 siRNA (n = 4 replicates/treatment). Data analyzed using 1-way ANOVA followed by Dunnett’s multiple-comparison test (B and C) or unpaired 2-tailed Student’s t test (D–F). All data represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001; ****P < 0.0001.

### NR mediated suppression of type I IFN is independent of sirtuin knockdown.


The nicotinamide adenine dinucleotide (NAD+)-dependent sirtuin family of deacylase enzymes are proposed to contribute to immunomodulation ([[#^ref-37|37]],[[#^ref-38|38]]), and nicotinamide riboside (NR) has been shown to increase deacetylase activity of numerous sirtuin enzymes ([[#^ref-39|39]]). At the same time, it is predicted that only SIRT1, SIRT3, and SIRT5 have sufficiently high Km values where NAD+ levels may be rate limiting ([[#^ref-40|40]]). Nevertheless, we generated small interfering RNA (siRNA) targeted knockdown of 5 mammalian family members in primary human monocytes to assay type I interferon (IFN) signaling in the presence or absence of NR. Sirtuin knockdown efficiency was 60% or greater in all siRNA experiments (Supplemental Figure 3C). However, we found that the blunting effect of NR on IFN-β secretion was not attenuated by the knockdown of these sirtuin enzymes (Supplemental Figure 3D).

> [!note]
> Sirtuin independence is endpoint-restricted.
> Each sirtuin was knocked down individually and activity was not assayed, so redundancy is not excluded. NR effects are sirtuin-dependent in other systems: SIRT3-dependent PGE2 synthesis and macrophage migration (*Cells* 2024), SIRT1-dependent attenuation in alcohol-stimulated macrophages (*Lab Invest* 2021), AMPK–SIRT3 in microglia (2024), and the CD38/NAD/SIRT1/EZH2 axis in SLE CD8+ T cells (*Cell Rep* 2020). Accurate restatement: no single sirtuin knockdown abolished the effect in this assay.

### NR-mediated increase in inosine level reduces type I IFN signaling.


> [!tip]
> How to read this section (annotation)
> Chain being tested: NR → ↑ pentose-phosphate-pathway intermediates (ribose-5-phosphate) → ↑ purine salvage → ↑ inosine → mTORC1 activation (↑ phospho-S6) → ↓ autophagy → ↓ IFN-β. Evidence per link: metabolomics flags inosine (Fig 6); adding inosine alone reproduces NR (↓ LC3-II, ↑ phospho-S6, ↓ phospho-IRF3, ↓ IFN-β, TNF-α spared); hypoxanthine (inosine's precursor) also works, adenosine/uric acid do not — arguing against generic purine/adenosine-receptor effects; methotrexate (purine-synthesis inhibitor) blocks NR, arguing purine production is required. Untested here: whether inosine rises in trial participants in vivo, and its receptor-level mechanism.

Given that nicotinamide adenine dinucleotide (NAD+) functions as a coenzyme in a large number of redox-dependent enzymatic reactions, a challenge arising was to delineate which, if any, of these metabolic processes may contribute to the immunomodulatory effect of nicotinamide riboside (NR). To narrow down potential metabolic pathways, we employed a targeted metabolomics approach to assay the effect of NR on naive and lipopolysaccharide (LPS)-stimulated monocyte steady-state metabolite levels. Using orthogonal partial least squared discrimination analysis (OPLS-DA) to model metabolite abundance in vehicle and NR-supplemented naive and activated monocytes, we identified the metabolites that best distinguished between vehicle control and NR-supplemented groups as those candidates with a variables of prediction score greater than 1.5. The OPLS-DA score scatterplot showed clear separation between NR and vehicle control sample clusters, both at baseline and in response to LPS stimulation, with no significant outliers (Figure 6A). Unsurprisingly, NAD+ metabolic intermediates predominated, and other NR-responsive metabolites in monocytes included changes in the steady-state levels of intermediates in the pentose phosphate pathway (PPP) and in purine metabolism (Figure 6B). Subsequent pathway analysis identified purine metabolism as the most highly significantly distinguishing pathway following the expected role of changes in nicotinate and nicotinamide metabolism in naive and LPS-activated monocytes (Figure 6C). The heatmap of relative levels of NAD+, PPP, and purine pathway metabolites showed the similar NR induction of these metabolites at baseline and in response to LPS (Figure 6D). The relative abundance of these metabolites is shown in Figure 6E and Supplemental Figure 4. Given that the purine intermediate inosine confers antiinflammatory effects ([[#^ref-41|41]]) and inosine levels function as a nutrient sensor for the autophagy mediator mechanistic target of rapamycin complex 1 (mTORC1) ([[#^ref-42|42]]), we explored the effect of inosine supplementation on autophagy and type I interferon (IFN) secretion in monocytes. The supplementation of LPS-activated monocytes with inosine blunted autophagy and increased phosphorylation of the mTORC1 substrate S6 (Figure 7, A–C). In parallel, inosine supplementation blunted the temporal phosphorylation of IRF-3 in response to LPS stimulation (Figure 7, D and E). These effects of inosine similarly blunted LPS-stimulated IFN-β release (Figure 7F). Interestingly, hypoxanthine, the salvage pathway intermediate for inosine production, mirrored the effect of inosine in blunting INF-β secretion, whereas adenosine and uric acid did not (Figure 7F). The selective immunomodulatory effects of inosine and hypoxanthine were exemplified in that they had no effect on TNF-α release in response to LPS (Figure 7G). Interestingly, in the context of LPS monocytic activation, the purine synthesis inhibitor methotrexate ([[#^ref-43|43]]) attenuated the NR-mediated blunting of autophagy (Figure 7H) and IFN-β secretion (Figure 7I).

**Figure 6 NR incubation increases pentose phosphate pathway and purine intermediates in naive and activated monocytes.(A) OPLS-DA score scatterplot showing clear separation between vehicle and NR-supplemented sample clusters at both baseline and in response to LPS stimulation, with no significant outliers (n = 7 individuals/group). (B) Bar plot of metabolites with VIP score greater than 1.5 that best distinguished between the vehicle control and NR-supplemented groups. (C) Pathway enrichment analysis on significantly different metabolites in vehicle control and NR-supplemented groups at baseline (naive) and in response to LPS (activated). (D) The heatmap on relative levels of metabolites with VIP score greater than 1.5 in vehicle control and NR-supplemented groups at baseline and in response to LPS activation. (E) Relative abundance of inosine, NAD+, ADP, and ribose 5-P in vehicle control and NR-supplemented groups. Data analysis of substrate levels (E) was performed using unpaired 2-tailed Student’s t test. Data represented as mean ± SEM. *P < 0.05; ***P < 0.001.**

![Figure 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6ef/8884917/f59dd74e86ab/jci-132-139828-g084.jpg)


Figure 6NR incubation increases pentose phosphate pathway and purine intermediates in naive and activated monocytes.(A) OPLS-DA score scatterplot showing clear separation between vehicle and NR-supplemented sample clusters at both baseline and in response to LPS stimulation, with no significant outliers (n = 7 individuals/group). (B) Bar plot of metabolites with VIP score greater than 1.5 that best distinguished between the vehicle control and NR-supplemented groups. (C) Pathway enrichment analysis on significantly different metabolites in vehicle control and NR-supplemented groups at baseline (naive) and in response to LPS (activated). (D) The heatmap on relative levels of metabolites with VIP score greater than 1.5 in vehicle control and NR-supplemented groups at baseline and in response to LPS activation. (E) Relative abundance of inosine, NAD+, ADP, and ribose 5-P in vehicle control and NR-supplemented groups. Data analysis of substrate levels (E) was performed using unpaired 2-tailed Student’s t test. Data represented as mean ± SEM. *P < 0.05; ***P < 0.001.

**Figure 7 NR-mediated induction of inosine reduces autophagy and monocytic IFN-β production.(A) Representative immunoblot of LC3 (I and II), p62, Lamp1, and phospho-S6 in human monocytes preincubated with vehicle or NR or inosine for 1 hour followed by LPS stimulation (10 ng/mL for 5 hours). Quantification of LC3-II (B) or phospho-S6 level (C) in vehicle-, NR-, or inosine-incubated monocytes normalized to GAPDH level (n = 4–5 replicates, 2 experiments). (D) Representative immunoblot of phospho-IRF3 level in human monocytes pretreated with vehicle or inosine (0.5 μM) overnight followed by LPS stimulation (10 ng/mL for 30 minutes, 60 minutes, 90 minutes). (E) Quantification of phospho-IRF3 level at 30 minutes after LPS stimulation normalized to vinculin level (n = 4, 4 experiments). (F) IFN-β production and (G) TNF-α induced by LPS (10 ng/mL for 7 hours) were measured by ELISA from monocytes incubated overnight with NR, inosine (Inos), hypoxanthine (Hpxn), uric acid (UA), or adenine (Ade) (n = 5–10 replicates/treatment; representative results from 2 experiments). (H) Representative immunoblot and quantification of LC3 (I and II) in human monocytes incubated overnight with vehicle, NR, or NR + methotrexate (MTX) (n = 6, 3 experiments). (I) IFN-β production induced by LPS (10 ng/mL for 7 hours) was measured by ELISA from monocytes treated with vehicle control, NR, or NR + MTX overnight (n = 10 replicates/treatment; representative results from 2 experiments). Data analysis using 1-way ANOVA followed by Dunnett’s multiple-comparison test (B, C, F, and G) or unpaired 2-tailed Student’s t test (E) or 1-way ANOVA followed by Tukey’s multiple-comparison test (H and I). All data represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001; ****P < 0.0001.**

![Figure 7](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6ef/8884917/e8a1fc202074/jci-132-139828-g085.jpg)


Figure 7NR-mediated induction of inosine reduces autophagy and monocytic IFN-β production.(A) Representative immunoblot of LC3 (I and II), p62, Lamp1, and phospho-S6 in human monocytes preincubated with vehicle or NR or inosine for 1 hour followed by LPS stimulation (10 ng/mL for 5 hours). Quantification of LC3-II (B) or phospho-S6 level (C) in vehicle-, NR-, or inosine-incubated monocytes normalized to GAPDH level (n = 4–5 replicates, 2 experiments). (D) Representative immunoblot of phospho-IRF3 level in human monocytes pretreated with vehicle or inosine (0.5 μM) overnight followed by LPS stimulation (10 ng/mL for 30 minutes, 60 minutes, 90 minutes). (E) Quantification of phospho-IRF3 level at 30 minutes after LPS stimulation normalized to vinculin level (n = 4, 4 experiments). (F) IFN-β production and (G) TNF-α induced by LPS (10 ng/mL for 7 hours) were measured by ELISA from monocytes incubated overnight with NR, inosine (Inos), hypoxanthine (Hpxn), uric acid (UA), or adenine (Ade) (n = 5–10 replicates/treatment; representative results from 2 experiments). (H) Representative immunoblot and quantification of LC3 (I and II) in human monocytes incubated overnight with vehicle, NR, or NR + methotrexate (MTX) (n = 6, 3 experiments). (I) IFN-β production induced by LPS (10 ng/mL for 7 hours) was measured by ELISA from monocytes treated with vehicle control, NR, or NR + MTX overnight (n = 10 replicates/treatment; representative results from 2 experiments). Data analysis using 1-way ANOVA followed by Dunnett’s multiple-comparison test (B, C, F, and G) or unpaired 2-tailed Student’s t test (E) or 1-way ANOVA followed by Tukey’s multiple-comparison test (H and I). All data represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001; ****P < 0.0001.

### NR blunts LPS-induced type 1 IFN production in healthy participants and patients with SLE.


To assess whether these mechanisms were operational in the human study, we resuspended cryopreserved peripheral blood mononuclear cells (PBMCs) and isolated and cultured monocytes from the placebo and nicotinamide riboside (NR)-supplemented study groups. Consistent with the ex vivo NR administration effects, the prior in vivo supplementation with NR blunted steady-state transcript levels of genes encoding interferon (IFN)-β and its responsive chemokine C-X-C motif chemokine ligand 10 (CXCL10), while the TNF-α transcript level remained unchanged after lipopolysaccharide (LPS) stimulation (Figure 8A). In parallel, LPS-stimulated monocytes exposed to NR in vivo showed blunted release of IFN-β with no effect on TNF-α secretion (Figure 8, B and C). These data demonstrated that NR supplementation in individuals sufficiently recapitulated the NR type I IFN effects elucidated in primary monocyte cultures ([[#^ref-24|24]]).

**Figure 8 NR blunts monocytic type I IFN in healthy volunteers and in monocytes from patients with SLE.(A) Relative mRNA expression of IFNB, CXCL10, and TNFA in cryopreserved monocytes from healthy volunteers exposed to the placebo or NR for 7 days (n = 8–10 individuals/group). (B) IFN-β and (C) TNF-α production measured by ELISA in parallel from cryopreserved monocytes described in Figure 7A (n = 8 individuals/group). (D) Venn diagram showing 22 overlapping DE genes between controls versus SLE (GSE131525) and placebo versus NR comparison (this study). (E) Heatmap on relative levels of 13 overlapping DE genes that were downregulated by NR. (F) A box plot of NAD+ concentration for the indicated SLEDAI score on the x axis is depicted. The dot/circle on each box plot represents individual NAD+ measurement for the indicated SLEDAI score. A trend line was generated using LOESS (locally estimated scatter plot smoothing). (G) IFN-β production induced by LPS (10 ng/mL for 6 hours) was measured by ELISA in monocytes from patients with SLE with different disease activity (inactive: SLEDAI ≤4; active: SLEDAI >4) that incubated with vehicle or NR for 16 hours (n = 17 for SLE inactive group; n = 16 for SLE active group). (H) Levels of NAD+, NMN, and ADPR from whole blood of healthy volunteers (HV) and patients with SLE measured by LC-MS (n = 16 for HV group; n = 19 for SLE group). (I) Representative immunoblot and quantification of LC3-II in SLE monocytes incubated with vehicle or NR for 16 hours and then stimulated with LPS (10 ng/mL) for 2 hours. Data were analyzed by unpaired 2-tailed Student’s t test (A–C, H, and I) or paired 2-tailed Student’s t test (G). All data represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001.**

![Figure 8](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6ef/8884917/5e6e800ce489/jci-132-139828-g086.jpg)


Figure 8NR blunts monocytic type I IFN in healthy volunteers and in monocytes from patients with SLE.(A) Relative mRNA expression of IFNB, CXCL10, and TNFA in cryopreserved monocytes from healthy volunteers exposed to the placebo or NR for 7 days (n = 8–10 individuals/group). (B) IFN-β and (C) TNF-α production measured by ELISA in parallel from cryopreserved monocytes described in Figure 7A (n = 8 individuals/group). (D) Venn diagram showing 22 overlapping DE genes between controls versus SLE (GSE131525) and placebo versus NR comparison (this study). (E) Heatmap on relative levels of 13 overlapping DE genes that were downregulated by NR. (F) A box plot of NAD+ concentration for the indicated SLEDAI score on the x axis is depicted. The dot/circle on each box plot represents individual NAD+ measurement for the indicated SLEDAI score. A trend line was generated using LOESS (locally estimated scatter plot smoothing). (G) IFN-β production induced by LPS (10 ng/mL for 6 hours) was measured by ELISA in monocytes from patients with SLE with different disease activity (inactive: SLEDAI ≤4; active: SLEDAI >4) that incubated with vehicle or NR for 16 hours (n = 17 for SLE inactive group; n = 16 for SLE active group). (H) Levels of NAD+, NMN, and ADPR from whole blood of healthy volunteers (HV) and patients with SLE measured by LC-MS (n = 16 for HV group; n = 19 for SLE group). (I) Representative immunoblot and quantification of LC3-II in SLE monocytes incubated with vehicle or NR for 16 hours and then stimulated with LPS (10 ng/mL) for 2 hours. Data were analyzed by unpaired 2-tailed Student’s t test (A–C, H, and I) or paired 2-tailed Student’s t test (G). All data represented as mean ± SEM. *P < 0.05; **P < 0.01; ***P < 0.001.

Since systemic lupus erythematosus (SLE) is a type I interferon (IFN)–linked disease, we wanted to explore the common IFN signaling genes that are perturbed in SLE and are also downregulated by nicotinamide riboside (NR). For this purpose, we utilized publicly available RNA sequencing (RNA-Seq) data from Gene Expression Omnibus (GEO) GSE131525, composed of sequencing data from monocytes isolated from healthy controls and patients with SLE. Differential gene expression analysis identified a large subset of differentially expressed (DE) genes that were enriched in the type I IFN signaling pathways. As expected, several of these DE genes were upregulated in SLE monocytes, supporting an upregulation of type I IFN in SLE (Supplemental Table 5). DE genes identified from this SLE GEO data set were then compared with the activated placebo versus NR supplementation DE genes in this study and revealed a subset of 22 overlapping genes (Figure 8D). Of those 22 genes, 13 were elevated in SLE (Supplemental Table 5) and blunted by NR (Supplemental Table 6) that included genes linked to nicotinamide adenine dinucleotide (NAD+) consumption (PARP14), innate immunity and autophagy (tripartite motif family protein 22 [TRIMM22]), the type I IFN pathway (IFN-induced protein with tetratricopeptide repeats [IFIT genes]), XIAP-associated factor 1 (XAF1), and the antiviral innate immune response receptor RIG-1 (DDX58) (Figure 8E).

To explore this interaction more directly, we extracted monocytes from patients with lupus with various degrees of disease activity as measured by the Systemic Lupus Erythematosus Disease Activity Index (SLEDAI) ([[#^ref-44|44]]). The study participants’ characteristics and immunosuppressive therapy are shown in Supplemental Tables 7 and 8. Interestingly, systemic lupus erythematosus (SLE) has been shown to evoke nicotinamide adenine dinucleotide (NAD+) depletion by induction of CD38 levels in monocyte and in cytotoxic CD8+ T cell populations, where levels in monocytes correlated with disease activity ([[#^ref-45|45]]) and where higher CD38 levels in SLE cytotoxic CD8+ T cells were associated with an impaired capacity to control infections ([[#^ref-46|46]]). Given these data, we first explored the baseline NAD+ levels in whole blood from this population. Our cohort included individuals with SLEDAI scores ranging from 0 to 10 that represent inactive (index ≤4) to mild to moderate disease (index >4). Interestingly, a bimodal distribution of NAD+ levels was found, with peak levels at a score of 4, with a relatively symmetrical distribution of steady-state levels across activity scores (Figure 8F). We then evaluated interferon (IFN)-β secretion in response to lipopolysaccharide (LPS) in these monocytes, comparing individuals with SLEDAI scores 4 or less and higher than 4, and found that both cohorts were equally responsive to IFN-β blunting by nicotinamide riboside (NR) (Figure 8G). To begin to explore the mechanism of higher NAD+ levels with inactive disease, we assessed NAD+ metabolic intermediates ([[#^ref-28|28]]) in the inactive group (index ≤4) compared with an age- and gender-matched control group. Here, we showed increased NAD+ and nicotinamide mononucleotide (NMN) levels as well as evidence of increased NAD+ consumption as implicated by increased levels of ADP ribose (ADPR) moieties of NAD+ in the inactive lupus cohort (Figure 8H). In parallel, transcript levels for indoleamine 2,3-dioxygenase 1 (IDO1), the first and rate-limiting enzyme for NAD+ de novo synthesis, and of CD38, PARP9, and PARP10, which promote NAD+ breakdown and consumption, were concordantly upregulated in the inactive SLE cohort monocytes as compared with healthy volunteers (Supplemental Figure 5). Together, these data suggest that both NAD+ production and consumption are activated in early or inactive disease, potentially as a component of intracellular monocytic antiinflammatory programing. This concept warrants further exploration. Finally, we assayed whether NR similarly blunted LC3-II lipidation in individuals with SLE, and found that here NR phenocopied the blunting of the autophagy signature in monocytes from individuals with lupus (Figure 8I).

## Discussion


Although there is growing evidence that nicotinamide adenine dinucleotide (NAD+) precursors confer antiinflammatory effects, the regulatory mechanisms remain incompletely characterized. This study demonstrated that nicotinamide riboside (NR) supplementation blunted lipopolysaccharide (LPS)-induced type I interferon (IFN) signaling, an important myeloid regulatory program, through increased NAD+ levels, the elevation of inosine, and the subsequent suppression of autophagy. These NR-induced effects were found to be operational in monocytes from healthy human volunteers and in monocytes from individuals with systemic lupus erythematosus (SLE), a systemic autoimmune disease characterized by enhanced type I IFN synthesis and a robust type I IFN gene signature ([[#^ref-47|47]]).

The role of nicotinamide adenine dinucleotide (NAD+) in monocyte/macrophage biology is probably context and signaling pathway specific. An example is that reduction in de novo synthesis of NAD+ in macrophages impairs phagocytosis and resolution of inflammation, with augmentation of macrophage reparative function by NAD+ restoration ([[#^ref-35|35]]). Furthermore, nicotinamide supplementation reduces inflammatory cytokines in macrophages during differentiation and polarization into reparative macrophages ([[#^ref-48|48]]). In contrast, the activation of murine macrophages by lipopolysaccharide (LPS) required an intact NAD+ salvage pathway to sustain aerobic glycolysis and canonical IL-1β–, TNF-, and IL-6–orchestrated inflammation ([[#^ref-34|34]]). Our study found that nicotinamide riboside (NR)-mediated elevation of NAD+ levels attenuated the type I interferon (IFN) signaling pathway in human monocytes and demonstrated this effect in vivo on a young and healthy population as well as ex vivo on middle-aged individuals in the lupus and control groups.

> [!note]
> Direction of NAD+ effects is pathway-specific.
> LPS-activated macrophages *require* NAMPT-dependent NAD+ salvage for GAPDH activity, aerobic glycolysis, and canonical IL-1β/TNF/IL-6 inflammation (Cameron et al., *Nat Immunol* 2019) — the opposite intervention logic, for a different endpoint than TRIF–[[TBK1]]–[[IRF3]] IFN-β. NR also increased PGE2 and macrophage migration in a SIRT3-dependent manner (*Cells* 2024), increased plasma IL-2 in a CKD trial (*CJASN* 2025), and lowered no inflammatory or symptom endpoint in long-COVID (*eClinicalMedicine* 2025) or Slow Age (preprint 2026) trials despite raised [[NAD+]]. The defensible claim is narrow: selective blunting of TLR4/TRIF type I interferon signalling in monocytes.

Autophagy is an integral component of type I interferon (IFN)–mediated viral clearance and can blunt type I IFN signaling via the sequestration and degradation of viral nucleic acids ([[#^ref-49|49]]). Furthermore, the autophagic vesicle formation protein subunit Atg5 functions as an essential mediator of type I IFN production in plasmacytoid dendritic cells (DCs) in response to vesicular stomatitis viral infection ([[#^ref-32|32]]). Additionally, IFN-α production in response to host DNA in autoimmune disease is dependent on the convergence of phagocytic and noncanonical autophagic pathways via LC3-associated phagocytosis ([[#^ref-50|50]]). Together, these data suggest complex, context-specific crosstalk between the regulation of autophagy and type I IFN signaling. In parallel, lipopolysaccharide (LPS) has been found to initiate autophagy in different cell types ([[#^ref-36|36]],[[#^ref-51|51]]). Interestingly, LPS induction of autophagy signals via the Toll-like receptor 4 (TLR4) signaling pathway, which is dependent on TIR-domain-containing adapter-inducing IFN-β (TRIF) (toll-interleukin-1 receptor domain-containing adaptor-inducing IFN-β) and independent of myeloid differentiation primary-response 88 (MyD88) (myeloid differentiation factor 88) ([[#^ref-52|52]]). Meanwhile, the activation of TANK-binding kinase 1 (TBK1) is important in autophagosome formation and in the stabilization of the lipidated states of autophagy mediators ([[#^ref-53|53]]). Hence, the role of nicotinamide riboside (NR) in blunting TBK1 phosphorylation and LPS-induced type I IFN (via TRIF signaling) highlights the parallel pathways for autophagy induction and type I IFN signaling and supports the concordance effect of NR in blunting these pathways.

> [!note]
> Autophagy suppression is a contested direction in SLE.
> Autophagy and [[Mitophagy]] usually *suppress* type I IFN by clearing cytosolic nucleic acid and signalling platforms: ATG5 depletion enhances IFN via mtROS–MAVS, and selective autophagy degrades cGAS, RIG-I, and IRF3 (Deretic, *Immunity* 2021). In SLE, IFNα impairs autophagic mtDNA degradation so cytosolic mtDNA drives [[STING]] signalling (*Cell Rep* 2018); failed mitophagy in *Irgm1*-null mice causes a type I interferonopathy (*Nat Immunol* 2021); and rapamycin-induced autophagy ameliorates lupus-prone mice. If NR suppresses autophagic clearance in chronic SLE monocytes — where autolysosomal degradation is already defective — the predicted effect on STING-driven IFN could be opposite in sign. This system (LC3-II, puncta, chloroquine flux; non-specific 3-MA/nocodazole/verapamil/methotrexate tools) does not measure mitophagy or cytosolic mtDNA, and cGAS/STING was explicitly left untested.

Autophagy is a nutrient- and redox stress–sensing intracellular quality control program. nicotinamide adenine dinucleotide (NAD+) functions as a coenzyme in numerous redox reactions, so the effect of nicotinamide riboside (NR) on metabolism could play myriad roles in blunting autophagy. This could be, in part, via modifying metabolite levels and/or by altering reductive equivalents, such as NADPH, to modify oxidative stress susceptibility. Targeted metabolomics was performed on naive and lipopolysaccharide (LPS)-stimulated primary monocytes after NR exposure to evaluate whether changes in metabolites may be operational in this biology. Numerous pentose phosphate pathway (PPP) and purine salvage pathway intermediates were increased by NR in both the basal state and in response to LPS. Interestingly, the levels of whole-cell NADP+ and NADPH were proportionally increased by NR with no change in their ratio. This argues against a change in the redox balance in the blunting of autophagy. Meanwhile, the other PPP intermediates D-sedoheptulose 7-phosphate and ribose-5-phosphate are downstream of PPP oxidoreductase enzymes. Ribose-5-phosphate also functions as a precursor for nucleotide biosynthesis and additional purine salvage pathway intermediates, including inosine and adenosine-5-diphosphate, which were similarly increased by NR. The elevation of the steady-state levels of these intermediates could be compatible with the combination of increased redox enzyme activities as well as a downstream bottleneck of the metabolism of these intermediates. This biochemistry requires further exploration. At the same time, although inosine confers antiinflammatory effects and blunts endotoxemia in mice ([[#^ref-54|54]]), its role in type I interferon (IFN) signaling does not appear to have been previously explored. Here, we showed that inosine replicated NR effects on inhibiting autophagy and by blunting IFN-β production. The mechanisms of action of inosine have not been extensively explored but confer protection through adenosine receptor signaling ([[#^ref-41|41]]) and by the generation of ATP to protect against nutrient-depletion stressors ([[#^ref-55|55]]). Inosine also appears to preferentially activate ERK signaling ([[#^ref-56|56]]), which in turn has context-specific modulatory effects on autophagy ([[#^ref-57|57]],[[#^ref-58|58]]). Although not studied here, these mechanisms may play a role in the modulation of autophagy in LPS-stimulated monocytes and warrant further exploration. At the same time, the role of pharmacological disruption of purine metabolism on immune function is complex, given that methotrexate, which we showed augmented LPS-mediated autophagy and type I IFN, exhibits clinical immunosuppressive effects. Methotrexate’s immunosuppressive action is multifactorial ([[#^ref-59|59]],[[#^ref-60|60]]), although interestingly, one of the modes of action blunts polyamine production, and spermidine is known to trigger autophagy ([[#^ref-61|61]]). Hence, further studies will be required to reconcile findings of methotrexate on NR effects on Toll-like receptor 4 (TLR4)-triggered monocytic type I IFN versus its broader immunosuppressive functions. Furthermore, given the myriad immunosuppressive agents employed to treat systemic lupus erythematosus (SLE), a reductionist approach would need to be undertaken to understand how different agents and their dosing modulate both NAD+ biology and autophagy.

The role of nicotinamide adenine dinucleotide (NAD+) metabolism in monocytes in systemic lupus erythematosus (SLE) has not been extensively examined. However, the levels of the CD38 receptor, which functions as an NADase, is elevated in T cells of patients with lupus with increased disease activity, and the stimulation with CD38 antibodies results in the production of Th1 and Th2 cytokines ([[#^ref-62|62]]). More recent evidence shows that elevated CD38 levels in CD8+ T cells from individuals with SLE reduces CD8+ T cell cytotoxicity ([[#^ref-46|46]]). Interestingly, this effect was found to be dependent on reduced activity of SIRT1, with subsequent epigenetic effects, and increased NAD+ degradation in CD8+ T cells was postulated to contribute to the known susceptibility to infections in patients with SLE ([[#^ref-46|46]]). Moreover, CD4+ and CD8+ T cells from individuals with elevated type I interferon (IFN) show elevated NAD+ degradation enzymes, including CD38 and poly(ADP-ribose) polymerases (PARPs) 9, 10, and 12 ([[#^ref-63|63]]). Furthermore, administration of IFN-α to CD8+ T cells reduced the NAD+/NADH ratio and the in vitro administration of nicotinamide mononucleotide augmented the NAD+/NADH ratio in CD8+ T cells ([[#^ref-63|63]]). Combining our findings with the effects on different T cell populations suggest that the perturbation of NAD+ metabolism may have more extensive effects on the pathogenesis of SLE. Furthermore, given that genome-wide association study (GWAS) supports a role of autophagy in lupus where autophagy is induced in B and T cells ([[#^ref-64|64]]), the finding that nicotinamide riboside (NR) blunts this program in monocytes from patients with SLE suggests that NR may have broader effects on SLE immunomodulation.

> [!note]
> CD38 phenocopy does not establish the clinical prediction.
> CD38 is not only an NADase (cyclase activity, B-cell-receptor co-receptor function, intracellular/soluble forms), and young CD38-knockout mice show no immune-cell NAD+ phenotype. The paper's own data are not a simple depletion model: whole-blood [[NAD+]] was *higher* in inactive SLE (SLEDAI ≤4) with concordant upregulation of synthesis (IDO1) and consumption (CD38, PARP9/10). Clinical testing used depleting anti-CD38 antibodies, whose effects cannot be attributed to NAD+ repletion: mezagitamab phase 1b (*Lupus Sci Med* 2024, n = 22) engaged target without CLASI/SLEDAI separation; CM313 phase Ib/IIa (*Signal Transduct Target Ther* 2025, n = 40) showed dose-dependent SRI-4 signals with more infections. In cutaneous lupus, lesional skin [[NAD+]], NMN, and cyclic ADP-ribose were lower than control (*Lupus Sci Med* 2025).

Finally, the beneficial effects of nicotinamide adenine dinucleotide (NAD+) precursor supplementation in individuals are most well-established for nicotinic acid and nicotinamide ([[#^ref-65|65]]). In contrast, although nicotinamide riboside (NR) has been found to be safe to administer in people, its effect on systemic metabolic perturbations in improving insulin sensitivity has been questioned ([[#^ref-66|66]]), and whether this salvage pathway intermediate has a benefit in vivo and/or in any particular organ system remains unknown ([[#^ref-65|65]]). In this study, we demonstrated that NR supplementation did modulate type I interferon (IFN) signaling and appeared to be operational in individuals’ monocytes.

> [!note]
> Human NR evidence and oral pharmacology (09_Dec_2026).
> Damgaard & Treebak (*Sci Adv* 2023) reviewed 25 human NR studies: few clinically relevant effects, frequent overinterpretation, NAD metabolites (MeNAM, NAAD) reflecting excretion rather than flux, and no demonstrated increase in muscle NAD+. Isolated positives include sputum IL-8 reduction in COPD (*Nat Aging* 2024: −52.6%, p = 0.030) and a small Werner-syndrome crossover (*Aging Cell* 2025); isolated negatives include unchanged IL-6 in COPD and Slow Age, and no cognition/fatigue benefit in long-COVID despite 2.6–3.1-fold NAD+ rises. Pharmacokinetically, whole-blood NR after oral dosing is ~0.02–0.05 µM versus the 0.5 mM used in culture; most oral NR is cleaved to nicotinamide and deamidated by gut microbiota to [[Nicotinic acid]], raising NAD+ mainly via Preiss–Handler/enterohepatic routes (*Sci Adv* 2025; *Nat Metab* 2026, NCT05517122). The in vivo monocyte effect may therefore be mediated by nicotinic acid, nicotinamide, microbiota metabolites, or systemic mediators (e.g. PGE2) rather than monocyte-intrinsic NR→NAD+→inosine signalling; inosine elevation was shown in cultured monocytes only.

Limitations in this study include that this was a pilot study and it would need to be repeated in a larger cohort in vivo where nicotinamide riboside (NR) should be administered to individuals with systemic lupus erythematosus (SLE) to evaluate its effect in the context of their complex therapeutic regimens. At the same time, in this randomized pilot study, intergroup differences were evident, including differences in lymphocyte number at baseline and fasting levels of glucose, insulin, and monocyte numbers (Supplemental Tables 1 and 2). These differences were no longer evident in the refed state when the analysis was performed; nevertheless, whether these baseline and fasting intergroup differences had an effect on the data needs further validation. Additionally, when the study was designed to assay the monocytic effects of NR at the transcript level (RNA-Seq), lipopolysaccharide (LPS) was included as the inflammatory trigger, and subsequent analysis uncovered that type I interferon (IFN) signaling was a prominent NR-modulated pathway. Further in vivo studies will be necessary to assess whether NR modulates cGAS/STING-mediated type I IFN signaling, which is implicated in autoimmune diseases, including SLE ([[#^ref-67|67]]). We also recognize that recent evidence shows that fasting modulates bone marrow sequestration of monocytes, and whether this plays any role in subsequence transcriptional profile of monocytes in response to refeeding and NR remains unknown. A technical limitation in studying this biology is the low abundance of monocytes in circulation, which limits the number of cells that can be isolated from the restricted amount of blood that can be drawn from individuals.

> [!note]
> TLR4/IFN-β in monocytes is not the dominant SLE axis, and pilot design limits apply.
> The major SLE IFN-α sources are [[Plasmacytoid Dendritic Cells]] via endosomal TLR7/TLR9 responding to immune complexes, SLE monocytes via [[cGAS]]–[[STING]], and neutrophils/NETs; TLR4 generally induces IFN-β, not IFN-α, unless cells are primed (IFN-α was not an endpoint here despite IFN-γ priming in culture). Design limits: RNA-seq n = 9 placebo / 12 NR; acknowledged baseline differences in lymphocytes, glucose, insulin, and monocytes; fasting/refeeding bone-marrow sequestration; healthy volunteers mean age 24 vs. SLE mean age 48, predominantly female and heterogeneously treated; SLE data entirely ex vivo; cryopreserved monocytes in the in vivo arm.

In conclusion, this study showed that nicotinamide riboside (NR) supplementation blunted type I interferon (IFN) activation in human monocytes acutely exposed to lipopolysaccharide (LPS). This immunomodulatory effect of NR functions in part via the restoration of nicotinamide adenine dinucleotide (NAD+) levels, through inosine signaling and by blunting autophagy in monocytic cells. Furthermore, this regulatory effect is operational in monocytes isolated from patients with systemic lupus erythematosus (SLE) that intrinsically exhibit evidence of enhanced basal type I IFN signaling. Finally, this study raises the question as to whether this NAD+ precursor ([[#^ref-68|68]]) may be a useful adjunctive supplement in patients with SLE, as dysregulation of both autophagy and the type I IFN pathway play crucial pathogenic roles in this disease.

> [!note]
> Same-laboratory extensions and a competing mechanism.
> The group has not extended the 2022 monocyte mechanism. Instead: NR blunts Th17 inflammation via SLIT2–ROBO1 in psoriasis (*Cell Rep Med* 2023; *JCI Insight* 2026, 27-participant RCT, CRP reduced); NR raises PGE2/CCR7-mediated macrophage migration via SIRT3 (*Cells* 2024); and monocyte type I IFN set-point is also set by fatty-acid-oxidation–derived acetyl-CoA and ACAT1-dependent histone acetylation at *Stat1*, demonstrated for LPS, STING (2′3′-cGAMP), and TLR3 stimuli and elevated in obese subjects' monocytes (*Sci Adv* 2025). Adjacent support: NR reverses age-related monocyte hyperinflammation after stroke (*J Neuroinflammation* 2025) and NRK1-derived NAD/H regulates CD4+ T-cell inflammatory capacity (*Nat Commun* 2026). No independent human replication of the inosine branch exists.

> [!important]
> Evidence tiers after follow-up (09_Dec_2026).
> Tier 4: NR blunts LPS-induced IFN-β with TNF-α sparing in human monocytes. Tier 5 (untested/contested): the NAD+→autophagy-suppression→inosine chain as the in vivo mechanism; reduction of type I IFN activity in SLE in vivo (under test in NCT06032923, readout not before 2027–2028); and autophagy suppression as a therapeutically favourable direction in SLE. Entities in these annotations without notes in src/notes/: Inosine, nicotinamide (NAM), ACAT1, BST1, mezagitamab, CM313.

## Methods


### Study design and participants.


This pilot study was performed at the NIH Clinical Center on 35 individuals with an average age of 24 years and average BMI of 24. Healthy volunteers were screened prior to signing consent, and study participants were then randomly assigned to a 7-day supplementation of either nicotinamide riboside (NR) (1000 mg daily) or a matching placebo. After 1 week of therapy, study participants underwent a 24-hour fast followed by an early morning, fixed 500-calorie meal. Blood draw was taken before and 3 hours after feeding. Participants had a choice between 2 isocaloric breakfasts: (a) vegetable omelet, toast with butter and jelly, and orange juice; or (b) oatmeal with walnuts, brown sugar, dried cranberries, and milk. The schematic of the blood draw protocol and immune function studies is shown in Figure 1A. The study participants’ serum insulin, glucose, and growth hormone levels at the end of the 24-hour fast and 3 hours after the fixed-calorie meal are shown in Supplemental Figure 1B and Supplemental Table 1.

All patients with systemic lupus erythematosus (SLE) (n = 60) fulfilled the revised American College of Rheumatology classification criteria ([[#^ref-69|69]]). As controls, age- and sex-matched healthy volunteers were recruited (n = 23) through the healthy blood donor population at the NIH Clinical Center Blood Bank. The average age for the patients with SLE was 48 years and for the healthy donors was 46 years. All study participants were females except 3 males with SLE who were included in the whole-blood nicotinamide adenine dinucleotide (NAD+) measurement. The disease activity score for the patients with SLE was measured using the Systemic Lupus Erythematosus Disease Activity Index (SLEDAI) scoring system ([[#^ref-44|44]]). The study participants’ demographics, range of SLEDAI scores, and the therapy being administered are described in Supplemental Table 8.

### Human monocyte cultures.


Primary peripheral blood mononuclear cells (PBMCs) were isolated from human blood by density centrifugation using Lymphocyte Separation Medium (MP Biomedicals). Monocytes were negatively selected (monocyte isolation kit from Miltenyi Biotec). Monocytes were then plated 0.15 × 106/well onto 96-well plate (for enzyme-linked immunosorbent assay (ELISA)) or 106/well onto 12-well plates (for RNA isolation or Western blotting) in RPMI media supplemented with 10% human serum. Elutriated monocytes were obtained from the blood bank of NIH.

### RNA-Seq and bioinformatics analysis.


Total RNA was extracted with the NucleoSpin RNA kit (Takara), and RNA quality was assessed by Agilent Bioanalyzer. Libraries were prepared using TruSeq stranded mRNA kit (Illumina) and sequenced in a HISeq 3000 (Illumina) by the DNA Sequencing and Genomics Core at National Heart, Lung, and Blood Institute (NHLBI). FastQC (http://www.bioinformatics.babraham.ac.uk/projects/fastqc) was used to confirm the quality of RNA sequencing (RNA-Seq) FASTA files. Adaptor trimming, RNA-Seq alignment, principal component analysis (PCA), and differential pathway analysis were performed as previously described ([[#^ref-20|20]]). Genes with P value less than 0.05 were considered differentially expressed (DE).

### Inhibitors, siRNA, and nucleofection of human monocytes.


nicotinamide riboside (NR) (ChromaDex) cell incubation (0.5 mM) for 16 hours was used prior to the subsequent assays. poly(ADP-ribose) polymerase (PARP) inhibitor rucaparib camsylate (Sigma-Aldrich) and CD38 inhibitor apigenin (MilliporeSigma) were used in cell culture at 10 μM or 20 μM for 8 hours, respectively. Autophagy-related inhibitors or activator were used in the following concentrations for overnight incubation with the cells: 3-MA (5 mM), nocodazole (1 μg/mL), chloroquine (10 μM), and verapamil (50 μM). Primary human monocytes were incubated with purine metabolism–related chemicals at the following concentrations overnight before lipopolysaccharide (LPS) stimulation: inosine (0.5–5 μM), hypoxanthine (5 μM), uric acid (5 μM), adenine (5 μM), and methotrexate (50–100 μM). ON-TARGETplus small interfering RNA (siRNA) for gene knockdown was utilized targeting CD38, sirtuins (Sirt1, Sirt2, Sirt3, Sirt5, and Sirt7), and autophagy proteins (ULK1, ATG3, ATG5) (Dharmacon, Horizon Discovery). siRNA was incubated with a mixture of nucleofection solution (Human Monocytes Nucleofector kit; Lonza) and primary human monocytes and placed in nucleofection cuvettes subjected to program Y-010 for the Nucleofector 2b device (Lonza). After nucleofections, 500 μL RPMI medium was immediately added into cuvettes. Cells were then plated in a 96-well plate or 12-well plate and incubated at 37°C under 5% CO2 for 36 hours before assays.

### RNA isolation and qPCR analysis.


Total RNA was extracted from monocytes (NucleoSpin RNA kit, Takara) and quantified (NanoDrop Spectrophotometer, Thermo Fisher Scientific). cDNA was synthesized with the SuperScript III First-Strand Synthesis System for reverse-transcription polymerase chain reaction (RT-PCR) (Thermo Fisher Scientific). Real-time quantitative polymerase chain reaction (qPCR) was performed using FastStart Universal SYBR Green Master (Rox) (Roche Holding) and run on LightCycler 96 Systems (Roche Holding). Transcript levels of interferon (IFN)-β, TNF-α, C-X-C motif chemokine ligand 10 (CXCL10), and 18s rRNA were measured using validated gene-specific primers (QIAGEN). Primers for interferon-stimulated genes (ISGs) were custom-synthesized at IDT Inc. Relative gene expression was quantified by normalizing cycle threshold values with 18S rRNA using the 2–ΔΔCt cycle threshold method.

### Western blotting.


Human monocytes were lysed using RIPA buffer supplemented with protease inhibitor cocktail (Roche) and phosphatase inhibitors (Sigma-Aldrich). Lysates were separated by NuPAGE 4%–12% Bis-Tris Protein Gels (Thermo Fisher Scientific) and transferred to nitrocellulose membranes (Trans-Blot Turbo Transfer System (Bio-Rad). Membranes were blocked with 50% Odyssey Blocking buffer in PBS-T (0.1% Tween 20 in PBS) and incubated with appropriate antibodies overnight at 4°C. The following antibodies were used: signal transducer and activator of transcription 1 (STAT1), phospho-STAT1(Y701), signal transducer and activator of transcription 2 (STAT2), phospho-STAT2 (Y690), TANK-binding kinase 1 (TBK1), phospho-TBK1 (Ser172), LAMP1 (D2D11) XP, SQSTM1/p62, phospho-S6 (Ser235/236), glyceraldehyde-3-phosphate dehydrogenase (GAPDH), and β-actin (Cell Signaling Technology); interferon regulatory factor 3 (IRF3) and phospho-IRF3 (S386) (Abcam); and LC3 and vinculin (Sigma-Aldrich). Antibody suppliers and catalog numbers are shown in Supplemental Table 10. Primary antibody incubations were followed by incubation with IRDye secondary antibodies for 1 hour at room temperature. Immunoblots were imaged using Odyssey CLx Imaging System (LI-COR Biosciences). Protein band intensity was quantified using ImageJ (NIH) and normalized to β-actin or vinculin. Detailed information about antibodies used in this study is summarized in Supplemental Table 10.

### Cell stimulation and cytokine/chemokine assays.


Human monocytes were incubated at 1.5 × 106 cells per mL in a 96-well plate in complete RPMI medium (25 mM HEPES plus 10% human serum in RPMI medium) and primed with 100 ng/mL human interferon (IFN)-γ (R&D Systems) for 16 hours before stimulations with 10 ng/mL lipopolysaccharide (LPS) (Ultrapure Salmonella Minnesota R595; Enzo Life Sciences) for 6–8 hours. Cell culture supernatants were collected, centrifuged to remove cells and debris, and stored at –80°C for later analysis. Cytokines of human IFN-α2, IFN-β, and TNF-α and chemokine C-X-C motif chemokine ligand 10 (CXCL10) were assayed by enzyme-linked immunosorbent assay (ELISA) (R&D Systems). Results were normalized to cell number as determined by the CyQuant cell proliferation assay (Invitrogen).

### LC-MS measurement of NAD+ and related analytes.


First, 100 μL snap-frozen whole blood from each study participant and reconstitution immediately prior to liquid chromatography–mass spectrometry (LC-MS) analysis ([[#^ref-28|28]]). Internal standards were stable isotope analogs of nucleotides and nucleosides labeled with 13C glucose. NAAD was the only nucleotide of interest not having a labeled analog; 13C10 NAD was used as its internal standard. d3-methyl-4-pyridone-3-carboxamide was used as internal standard for methyl-4-pyridone-3-carboxamide. A Waters Acquity TQD liquid chromatography-mass spectrometer (LC-MS) was used to separate and quantify analytes. Nucleotides were determined using a 2.1 × 100 mm Hypercarb analytical column (Thermo Fisher Scientific) with a mobile phase of (a) 7.5 mM ammonium acetate + 0.05% NH4OH and (b) acetonitrile + 0.05% NH4OH. A gradient elution was used with analytes eluting from 4 to 10 minutes. The total run time was 19 minutes.

### Metabolomics and data analysis.


Human monocyte cultures were supplemented with 0.5 mM nicotinamide riboside (NR) or vehicle control for 24 hours without lipopolysaccharide (LPS) stimulation (naive monocytes) or with 1 ng/mL LPS for 1 hour (activated monocytes). Cells were the scraped off the plates and centrifuged at 4°C for 10 minutes, and cell pellets were collected and snap-frozen in liquid nitrogen. Frozen pellets were thawed at 4°C for an hour, and 0.5 mL of cold 80:20 methanol/water was added for protein precipitation. The methanol/water mixture contained 13C-glucose and 13C-glutamic acids as reference standards. Supernatants were dried and reconstituted in LC-matching solvent containing 13C-tyrosine and 13C-lactate reference standards to monitor the liquid chromatography–mass spectrometry (LC-MS) assay performance. Targeted LC-MS metabolite analysis was performed on a duplex LC-MS system composed of 2 Shimadzu UPLC pumps, CTC Analytics PAL HTC-xt temperature-controlled auto-sampler, and AB Sciex 6500+ Triple Quadrupole MS equipped with electrospray ionization source. UPLC pumps were connected to the auto-sampler in parallel and were able to perform 2 chromatography separations independently from each other. Each sample was injected twice on 2 identical analytical columns (Waters XBridge BEH Amide XP) performing separations in hydrophilic interaction LC (HILIC) mode. MS data acquisition was performed in multiple reaction–monitoring (MRM) mode. The LC-MS system was controlled using AB Sciex Analyst 1.6.3 software. The LC-MS assay targeted 363 metabolites and 4 spiked stable isotope-labeled internal standards (SILISs). Measured MS peaks were integrated using AB Sciex MultiQuant 3.0.3 software. In addition to the study samples, 2 sets of quality controls (QCs) were used to monitor the assay performance as well as data reproducibility. QC(S) was a pooled human serum sample used to monitor the assay performance and QC(I) was pooled study samples (pooled after sample preparation) used to monitor data reproducibility. Median coefficient of variation (CV) was 7.70% and 8.45% for QC(I) and QC(S), respectively, for the monocyte extracts. Metabolite abundance was normalized to protein content. Multivariate modeling was performed using Simca software (version 15, Umetrics), and pathway analysis was performed using MetaboAnalyst 5.0 (metaboanalyst.ca).

### Data and materials availability.


All data associated with this study are present in the paper or supplemental material. The mRNA-Seq data sets can be accessed at Gene Expression Omnibus (GEO) GSE192536 (https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE192536).

### Statistics.


Statistical analysis was performed using Prism 7 software (GraphPad) and results are represented as mean ± standard error of the mean (SEM) unless otherwise indicated. Comparisons of 2 groups were calculated using a paired or unpaired 2-tailed Student’s t test. Comparisons of more than 2 groups were calculated using 1-way analysis of variance (ANOVA) followed by a multiple-comparison test (Dunnett’s or Tukey’s). Two-way ANOVA was used if there were 2 independent variables. For all tests, a P value less than 0.05 was considered significant.

### Study approval.


To study the effect of nicotinamide riboside (NR) on monocytes, healthy volunteers were recruited at the NIH Clinical Center and provided consent on an IRB-approved protocol (NHLBI Study to Evaluate the Effect of Nicotinamide Riboside on Immunity, ClinicalTrials.gov NCT02812238). The blood from healthy volunteers for functional validation studies in monocytes was obtained from individuals who consented to and enrolled in the NIH Clinical Center blood bank protocol (ClinicalTrials.gov NCT00001846). Patients with systemic lupus erythematosus (SLE) were similarly recruited and provided informed written consent on an IRB-approved protocol (NIAMS SLE natural history protocol, ClinicalTrials.gov NCT00001372).

## Author contributions


JW, KS, and MNS conceived the project. MNS and MJK secured funding. JW, KS, LPB, CB, MJK, MP, and MNS designed the experiments. RDH and LPB recruited study participants. JW, KS, AL, AMM, VS, MB, SH, RT, MSS, KW, and LPB carried out experiments. JW, KS, SH, AMM, VS, CB, MJK, MP, KW, and MNS analyzed data. JW, KS, and MNS wrote the manuscript. CB, RT, KW, and MJK edited the manuscript.

## Supplementary Material


Supplemental data

ICMJE disclosure forms

Supplemental table 3

Supplemental table 4

Supplemental table 5

Supplemental table 6

Supplemental table 8

## Acknowledgments


We thank Myron Waclawiw of the National Heart, Lung, and Blood Institute (NHLBI) Biostatistics Branch for assistance with clinical protocol design. We acknowledge ChromaDex for supplying nicotinamide riboside (NR) and matching placebo capsules and NR for the cell culture studies. We also thank Yun-Wei A. Hsu for her support of the metabolomics analysis at the Northwest Metabolomics Research Center (NIH grant 1S10OD021562-01) and Mingzeng Zhang, Zerai Manna, and Sarfaraz Hasni for support in securing clinical samples and acquiring data for the lupus cohort. Funding was received from the NHLBI Division of Intramural Research (ZIA-HL005102 to MNS), NIH Bench to Bedside award (HL-129510-04S1 to MNS and RT), and National Institute of Arthritis and Musculoskeletal and Skin Diseases (NIAMS) Division of Intramural Research (ZIA AR041199 to MJK).

### 01/13/2022

Version 1.

01/13/2022

In-Press Preview

### 03/01/2022

Version 2.

03/01/2022

Electronic publication

## Funding Statement


Bench to Bedside funding to support NAD metabolomics work

## Footnotes


Conflict of interest: CB is the Chief Scientific Advisor for ChromaDex.Copyright: © 2022, Wu et al. This is an open access article published under the terms of the Creative Commons Attribution 4.0 International License.Reference information: J Clin Invest. 2022;132([[#^ref-5|5]]):e139828.https://doi.org/10.1172/JCI139828.

## Contributor Information


Jing Wu, Email: jing.wu@nih.gov.

Komudi Singh, Email: komudi.singh@nih.gov.

Amy Lin, Email: alin27312@gmail.com.

Allison M. Meadows, Email: allison.meadows@nih.gov.

Kaiyuan Wu, Email: kaiyuan.wu@nih.gov.

Vivian Shing, Email: vivian.shing@nih.gov.

Maximilian Bley, Email: maximilian.bley@uni-jena.de.

Shahin Hassanzadeh, Email: hassanzs@nhlbi.nih.gov.

Rebecca D. Huffstutler, Email: rebecca.huffstutler@nih.gov.

Mark S. Schmidt, Email: marksschmidt@yahoo.com.

Luz P. Blanco, Email: luz.blanco@nih.gov.

Rong Tian, Email: rongtian@u.washington.edu.

Charles Brenner, Email: cbrenner@coh.org.

Mehdi Pirooznia, Email: mehdi.pirooznia@nih.gov.

Mariana J. Kaplan, Email: kaplanmj@mail.nih.gov.

Michael N. Sack, Email: sackm@nhlbi.nih.gov.

## References


1.Youm YH, et al. The ketone metabolite beta-hydroxybutyrate blocks NLRP3 inflammasome-mediated inflammatory disease. Nat Med. 2015;21(3):263–269. doi: 10.1038/nm.3804. ^ref-1

2.Johnson JB, et al. Alternate day calorie restriction improves clinical findings and reduces markers of oxidative stress and inflammation in overweight adults with moderate asthma. Free Radic Biol Med. 2007;42(5):665–674. doi: 10.1016/j.freeradbiomed.2006.12.005. ^ref-2

3.Fraser DA, et al. Serum levels of interleukin-6 and dehydroepiandrosterone sulphate in response to either fasting or a ketogenic diet in rheumatoid arthritis patients. Clin Exp Rheumatol. 2000;18(3):357–362. ^ref-3

4.Fann DY, et al. Intermittent fasting attenuates inflammasome activity in ischemic stroke. Exp Neurol. 2014;257:114–119. doi: 10.1016/j.expneurol.2014.04.017. ^ref-4

5.Choi IY, et al. A diet mimicking fasting promotes regeneration and reduces autoimmunity and multiple sclerosis symptoms. Cell Rep. 2016;15(10):2136–2146. doi: 10.1016/j.celrep.2016.05.009. ^ref-5

6.Rangan P, et al. Fasting-mimicking diet modulates microbiota and promotes intestinal regeneration to reduce inflammatory bowel disease pathology. Cell Rep. 2019;26(10):2704–2719. doi: 10.1016/j.celrep.2019.02.019. ^ref-6

7.Harvie MN, et al. The effects of intermittent or continuous energy restriction on weight loss and metabolic disease risk markers: a randomized trial in young overweight women. Int J Obes (Lond) 2011;35(5):714–727. doi: 10.1038/ijo.2010.171. ^ref-7

8.Wei M, et al. Fasting-mimicking diet and markers/risk factors for aging, diabetes, cancer, and cardiovascular disease. Sci Transl Med. 2017;9(377):eaai8700. doi: 10.1126/scitranslmed.aai8700. ^ref-8

9.Choi IY, et al. Nutrition and fasting mimicking diets in the prevention and treatment of autoimmune diseases and immunosenescence. Mol Cell Endocrinol. 2017;455:4–12. doi: 10.1016/j.mce.2017.01.042. ^ref-9

10.Stienstra R, et al. Inflammasome is a central player in the induction of obesity and insulin resistance. Proc Natl Acad Sci U S A. 2011;108(37):15324–15329. doi: 10.1073/pnas.1100255108. ^ref-10

11.Vandanmagsar B, et al. The NLRP3 inflammasome instigates obesity-induced inflammation and insulin resistance. Nat Med. 2011;17(2):179–188. doi: 10.1038/nm.2279. ^ref-11

12.Miyauchi T, et al. Up-regulation of FOXO1 and reduced inflammation by β-hydroxybutyric acid are essential diet restriction benefits against liver injury. Proc Natl Acad Sci U S A. 2019;116(27):13533–13542. doi: 10.1073/pnas.1820282116. ^ref-12

13.Amar J, et al. Energy intake is associated with endotoxemia in apparently healthy men. Am J Clin Nutr. 2008;87(5):1219–1223. doi: 10.1093/ajcn/87.5.1219. ^ref-13

14.Kheirandish-Gozal L, et al. Lipopolysaccharide-binding protein plasma levels in children: effects of obstructive sleep apnea and obesity. J Clin Endocrinol Metab. 2014;99(2):656–663. doi: 10.1210/jc.2013-3327. ^ref-14

15.David LA, et al. Diet rapidly and reproducibly alters the human gut microbiome. Nature. 2014;505(7484):559–563. doi: 10.1038/nature12820. ^ref-15

16.Goldberg EL, Dixit VD. Bone marrow: an immunometabolic refuge during energy depletion. Cell Metab. 2019;30(4):621–623. doi: 10.1016/j.cmet.2019.08.022. ^ref-16

17.Sack MN. Mitochondrial fidelity and metabolic agility control immune cell fate and function. J Clin Invest. 2018;128(9):3651–3661. doi: 10.1172/JCI120845. ^ref-17

18.Traba J, et al. Fasting and refeeding differentially regulate NLRP3 inflammasome activation in human subjects. J Clin Invest. 2015;125(12):4592–4600. doi: 10.1172/JCI83260. ^ref-18

19.Han K, et al. A pilot study to investigate the immune-modulatory effects of fasting in steroid-naive mild asthmatics. J Immunol. 2018;201(5):1382–1388. doi: 10.4049/jimmunol.1800585. ^ref-19

20.Han K, et al. Fasting-induced FOXO4 blunts human CD4(+) T helper cell responsiveness. Nat Metab. 2021;3(3):318–326. doi: 10.1038/s42255-021-00356-0. ^ref-20

21.Bieganowski P, Brenner C. Discoveries of nicotinamide riboside as a nutrient and conserved NRK genes establish a Preiss-Handler independent route to NAD+ in fungi and humans. Cell. 2004;117(4):495–502. doi: 10.1016/S0092-8674(04)00416-7. ^ref-21

22.Mills KF, et al. Long-term administration of nicotinamide mononucleotide mitigates age-associated physiological decline in mice. Cell Metab. 2016;24(6):795–806. doi: 10.1016/j.cmet.2016.09.013. ^ref-22

23.Hou Y, et al. NAD+ supplementation normalizes key Alzheimer’s features and DNA damage responses in a new AD mouse model with introduced DNA repair deficiency. Proc Natl Acad Sci U S A. 2018;115(8):E1876–E1885. doi: 10.1073/pnas.1718819115. ^ref-23

24.Elhassan YS, et al. Nicotinamide riboside augments the aged human skeletal muscle NAD+ metabolome and induces transcriptomic and anti-inflammatory signatures. Cell Rep. 2019;28(7):1717–1728. doi: 10.1016/j.celrep.2019.07.043. ^ref-24

25.Zhou B, et al. Boosting NAD level suppresses inflammatory activation of PBMCs in heart failure. J Clin Invest. 2020;130(11):6054–6063. doi: 10.1172/JCI138538. ^ref-25

26.Heer CD, et al. Coronavirus infection and PARP expression dysregulate the NAD metabolome: an actionable component of innate immunity. J Biol Chem. 2020;295(52):17986–17996. doi: 10.1074/jbc.RA120.015138. ^ref-26

27.Trammell SA, et al. Nicotinamide riboside opposes type 2 diabetes and neuropathy in mice. Sci Rep. 2016;6:26933. doi: 10.1038/srep26933. ^ref-27

28.Trammell SA, et al. Nicotinamide riboside is uniquely and orally bioavailable in mice and humans. Nat Commun. 2016;7:12948. doi: 10.1038/ncomms12948. ^ref-28

29.Hayes MP, et al. Regulation of interferon production by human monocytes: requirements for priming for lipopolysaccharide-induced production. J Leukoc Biol. 1991;50(2):176–181. doi: 10.1002/jlb.50.2.176. ^ref-29

30.Koren I, Kimchi A. Cell biology. Promoting tumorigenesis by suppressing autophagy. Science. 2012;338(6109):889–890. doi: 10.1126/science.1230577. ^ref-30

31.Kuma A, et al. The role of autophagy during the early neonatal starvation period. Nature. 2004;432(7020):1032–1036. doi: 10.1038/nature03029. ^ref-31

32.Lee HK, et al. Autophagy-dependent viral recognition by plasmacytoid dendritic cells. Science. 2007;315(5817):1398–1401. doi: 10.1126/science.1136880. ^ref-32

33.Vakifahmetoglu-Norberg H, et al. Pharmacologic agents targeting autophagy. J Clin Invest. 2015;125(1):5–13. doi: 10.1172/JCI73937. ^ref-33

34.Cameron AM, et al. Inflammatory macrophage dependence on NAD+ salvage is a consequence of reactive oxygen species-mediated DNA damage. Nat Immunol. 2019;20(4):420–432. doi: 10.1038/s41590-019-0336-y. ^ref-34

35.Minhas PS, et al. Macrophage de novo NAD+ synthesis specifies immune function in aging and inflammation. Nat Immunol. 2019;20(1):50–63. doi: 10.1038/s41590-018-0255-3. ^ref-35

36.Rah SY, et al. NAADP-mediated Ca(2+) signaling promotes autophagy and protects against LPS-induced liver injury. FASEB J. 2017;31(7):3126–3137. doi: 10.1096/fj.201601290R. ^ref-36

37.Preyat N, Leo O. Sirtuin deacylases: a molecular link between metabolism and immunity. J Leukoc Biol. 2013;93(5):669–680. doi: 10.1189/jlb.1112557. ^ref-37

38.Traba J, Sack MN. The role of caloric load and mitochondrial homeostasis in the regulation of the NLRP3 inflammasome. Cell Mol Life Sci. 2017;74(10):1777–1791. doi: 10.1007/s00018-016-2431-7. ^ref-38

39.Bonkowski MS, Sinclair DA. Slowing ageing by design: the rise of NAD+ and sirtuin-activating compounds. Nat Rev Mol Cell Biol. 2016;17(11):679–690. doi: 10.1038/nrm.2016.93. ^ref-39

40.Canto C, et al. NAD(+) metabolism and the control of energy homeostasis: a balancing act between mitochondria and the nucleus. Cell Metab. 2015;22(1):31–53. doi: 10.1016/j.cmet.2015.05.023. ^ref-40

41.Hasko G, et al. Immunomodulatory and neuroprotective effects of inosine. Trends Pharmacol Sci. 2004;25(3):152–157. doi: 10.1016/j.tips.2004.01.006. ^ref-41

42.Hoxhaj G, et al. The mTORC1 signaling network senses changes in cellular purine nucleotide levels. Cell Rep. 2017;21(5):1331–1346. doi: 10.1016/j.celrep.2017.10.029. ^ref-42

43.Vomero M, et al. Autophagy and rheumatoid arthritis: current knowledges and future perspectives. Front Immunol. 2018;9:1577. doi: 10.3389/fimmu.2018.01577. ^ref-43

44.Gladman DD, et al. Systemic lupus erythematosus disease activity index 2000. J Rheumatol. 2002;29(2):288–291. ^ref-44

45.Amici SA, et al. CD38 is robustly induced in human macrophages and monocytes in inflammatory conditions. Front Immunol. 2018;9:1593. doi: 10.3389/fimmu.2018.01593. ^ref-45

46.Katsuyama E, et al. The CD38/NAD/SIRTUIN1/EZH2 axis mitigates cytotoxic CD8 T cell function and identifies patients with SLE prone to infections. Cell Rep. 2020;30(1):112–123. doi: 10.1016/j.celrep.2019.12.014. ^ref-46

47.Thorlacius GE, et al. An update on the role of type I interferons in systemic lupus erythematosus and Sjögren’s syndrome. Curr Opin Rheumatol. 2018;30(5):471–481. doi: 10.1097/BOR.0000000000000524. ^ref-47

48.Weiss R, et al. Nicotinamide: a vitamin able to shift macrophage differentiation toward macrophages with restricted inflammatory features. Innate Immun. 2015;21(8):813–826. doi: 10.1177/1753425915602545. ^ref-48

49.Virgin HW, Levine B. Autophagy genes in immunity. Nat Immunol. 2009;10(5):461–470. doi: 10.1038/ni.1726. ^ref-49

50.Henault J, et al. Noncanonical autophagy is required for type I interferon secretion in response to DNA-immune complexes. Immunity. 2012;37(6):986–997. doi: 10.1016/j.immuni.2012.09.014. ^ref-50

51.Sul OJ, et al. Lipopolysaccharide (LPS)-induced autophagy is responsible for enhanced osteoclastogenesis. Mol Cells. 2017;40(11):880–887. doi: 10.14348/molcells.2017.0230. ^ref-51

52.Xu Y, et al. Toll-like receptor 4 is a sensor for autophagy associated with innate immunity. Immunity. 2007;27(1):135–144. doi: 10.1016/j.immuni.2007.05.022. ^ref-52

53.Deretic V. Autophagy in inflammation, infection, and immunometabolism. Immunity. 2021;54(3):437–453. doi: 10.1016/j.immuni.2021.01.018. ^ref-53

54.Hasko G, et al. Inosine inhibits inflammatory cytokine production by a posttranscriptional mechanism and protects against endotoxin-induced shock. J Immunol. 2000;164(2):1013–1019. doi: 10.4049/jimmunol.164.2.1013. ^ref-54

55.Jurkowitz MS, et al. Adenosine, inosine, and guanosine protect glial cells during glucose deprivation and mitochondrial inhibition: correlation between protection and ATP preservation. J Neurochem. 1998;71(2):535–548. doi: 10.1046/j.1471-4159.1998.71020535.x. ^ref-55

56.Welihinda AA, et al. The adenosine metabolite inosine is a functional agonist of the adenosine A2A receptor with a unique signaling bias. Cell Signal. 2016;28(6):552–560. doi: 10.1016/j.cellsig.2016.02.010. ^ref-56

57.Wang J, et al. A non-canonical MEK/ERK signaling pathway regulates autophagy via regulating Beclin 1. J Biol Chem. 2009;284(32):21412–21424. doi: 10.1074/jbc.M109.026013. ^ref-57

58.Kinsey CG, et al. Protective autophagy elicited by RAF-->MEK-->ERK inhibition suggests a treatment strategy for RAS-driven cancers. Nat Med. 2019;25(4):620–627. doi: 10.1038/s41591-019-0367-9. ^ref-58

59.Genestier L, et al. Immunosuppressive properties of methotrexate: apoptosis and clonal deletion of activated peripheral T cells. J Clin Invest. 1998;102(2):322–328. doi: 10.1172/JCI2676. ^ref-59

60.Chan ES, Cronstein BN. Methotrexate—how does it really work? Nat Rev Rheumatol. 2010;6(3):175–178. doi: 10.1038/nrrheum.2010.5. ^ref-60

61.Eisenberg T, et al. Induction of autophagy by spermidine promotes longevity. Nat Cell Biol. 2009;11(11):1305–1314. doi: 10.1038/ncb1975. ^ref-61

62.Pavon EJ, et al. Increased CD38 expression in T cells and circulating anti-CD38 IgG autoantibodies differentially correlate with distinct cytokine profiles and disease activity in systemic lupus erythematosus patients. Cytokine. 2013;62(2):232–243. doi: 10.1016/j.cyto.2013.02.023. ^ref-62

63.Buang N, et al. Type I interferons affect the metabolic fitness of CD8+ T cells from patients with systemic lupus erythematosus. Nat Commun. 2021;12(1):1980. doi: 10.1038/s41467-021-22312-y. ^ref-63

64.Qi YY, et al. Autophagy and immunological aberrations in systemic lupus erythematosus. Eur J Immunol. 2019;49(4):523–533. doi: 10.1002/eji.201847679. ^ref-64

65.Chini CCS, et al. Evolving concepts in NAD+ metabolism. Cell Metab. 2021;33(6):1076–1087. doi: 10.1016/j.cmet.2021.04.003. ^ref-65

66.Dollerup OL, et al. A randomized placebo-controlled clinical trial of nicotinamide riboside in obese men: safety, insulin-sensitivity, and lipid-mobilizing effects. Am J Clin Nutr. 2018;108(2):343–353. doi: 10.1093/ajcn/nqy132. ^ref-66

67.Kato Y, et al. Apoptosis-derived membrane vesicles drive the cGAS-STING pathway and enhance type I IFN production in systemic lupus erythematosus. Ann Rheum Dis. 2018;77(10):1507–1515. doi: 10.1136/annrheumdis-2018-212988. ^ref-67

68.Conze D, et al. Safety and metabolism of long-term administration of NIAGEN (nicotinamide riboside chloride) in a randomized, double-blind, placebo-controlled clinical trial of healthy overweight adults. Sci Rep. 2019;9(1):9772. doi: 10.1038/s41598-019-46120-z. ^ref-68

69.Hochberg MC. Updating the American College of Rheumatology revised criteria for the classification of systemic lupus erythematosus. Arthritis Rheum. 1997;40(9):1725. doi: 10.1002/art.1780400928. ^ref-69

## Associated Data


### Supplementary Materials


Supplemental data

ICMJE disclosure forms

Supplemental table 3

Supplemental table 4

Supplemental table 5

Supplemental table 6

Supplemental table 8
