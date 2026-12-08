---
title: cellgemma-report
source: cellgemma-report.pdf
tags: [pdf, parsed]
---

_2026-12-01_ 

# **Predicting Transcriptional Responses to Diverse Perturbations with CellGemma** 

**Eric Wang**<sup>*,1</sup> **, Parsa Mahmoudieh**<sup>*,1</sup> **, Wei Zhou**<sup>2,a</sup> **, Daniel Zhu**<sup>2,b</sup> **, Samuel Alber**<sup>1</sup> **, Michael Galkin**<sup>3</sup> **, Lukas Fesser**<sup>1</sup> **, Glenn Cameron**<sup>1</sup> **, James M. George**<sup>4,</sup><sup>_‡_</sup> **, Ahmad Humayun**<sup>1</sup> **, Dave Steiner**<sup>1</sup> **, Justin Chen**<sup>1</sup> **, Aarush Sahni**<sup>2,b</sup> **, Samuel I. Kim**<sup>2,b</sup> **, Katharine Kelley**<sup>1</sup> **, Vahab Mirrokni**<sup>3</sup> **, Zoubin Ghahramani**<sup>1</sup> **, Bryan Perozzi**<sup>3</sup> **, Carl H. June**<sup>2,b</sup> **, Zolt Arany**<sup>2,a,c</sup> **, Pushmeet Kohli**<sup>1</sup> **, Demis Hassabis**<sup>1</sup> **, Raia Hadsell**<sup>1</sup> **, Joelle Barral**<sup>1</sup> **, Daniel J. Baker**<sup>_†_,2,a,b</sup> **and Shekoofeh Azizi**<sup>_†_,1</sup> 

> 1Google DeepMind, 2University of Pennsylvania, 3Google Research, 4University of Michigan 

> _*These authors contributed equally. †These authors jointly supervised this work. Corresponding author(s): bakerdj@upenn.edu, shekazizi@google.com_ 

**Predicting how cells respond to genetic, chemical, and immunological interventions is central to elucidating cellular biology and guiding therapeutic development. This remains a major challenge for biological foundation models, with many approaches failing to outperform empirical baselines such as cell population-level mean responses. Here, we introduce CellGemma, an autoregressive language model for predicting transcriptional responses across small-molecule, genetic, cytokine, and clinical perturbations. CellGemma learns from more than 564 million single-cell profiles represented as 500 billion tokens and is fine-tuned on 10 datasets spanning 15,905 perturbations across 235 cell lines and 20 tissue lineages. By modeling residual deviations from populationaverage responses and representing genes as dedicated tokens, CellGemma focuses learning on context-specific variation beyond the shared response. Against eight competing methods across 32 held-out settings, it recovers 49% of the achievable biological signal on differential expression correlation, compared with 33% for a population-mean baseline and 31% for the best broad-coverage published model, making CellGemma the only broad-coverage method to surpass the population-mean baseline. Beyond benchmarking, we asked whether model-guided perturbations could increase cancer-cell antigen expression, sensitizing tumor cells to CAR T cells. In GPNMB-low or -negative thyroid carcinoma models, we performed virtual genome-wide gene knockdown and 15,000-compound screens to prioritize candidate modulators of GPNMB, a tumor-associated antigen. Prospective testing of perturbations absent from the training and evaluation data identified compounds that increased surface GPNMB expression and enhanced GPNMB CAR T cell killing, with effects varying across cell lines. These findings provide proof of concept for using foundation models to conduct virtual perturbation screens and prioritize experimentally testable hypotheses in cancer biology.** 

> aCardiovascular Institute; bCenter for Cellular Immunotherapies and Department of Pathology and Laboratory Medicine; cDepartment of Medicine and Department of Physiology, Perelman School of Medicine, University of Pennsylvania.<sup>_‡_</sup> Work conducted in collaboration with the Baker Lab at the University of Pennsylvania. 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

### **1. Introduction** 

Advances in artificial intelligence and machine learning have expanded our ability to predict molecular structure and function from sequence. AlphaFold [1, 25] predicts macromolecular structure from amino acid sequences, and AlphaGenome [5] predicts transcription and chromatin state from DNA. In parallel, sequence foundation models trained across evolutionary diversity capture functional and regulatory constraints: protein language models such as ESM [31] predict variant effects and fitness landscapes, while genomic models such as Evo 2 [9] learn regulatory grammar across domains of life. Together, these approaches show the promise of connecting sequence-level biochemistry to cellular phenotype [39]. 

Predicting cellular responses to interventions represents a distinct biological problem. Cellular transitions under chemical, genetic, or immunological perturbations depend on cell type, baseline state, and microenvironment. The importance of this problem is highlighted by the fact that over 90% of clinical candidates fail [21, 56], often because the targeted mechanism fails to alter disease biology across patient contexts [6]. Predicting transcriptional responses to perturbations would enable systematic evaluation of candidate targets and mechanisms across cellular states. 

Mapping perturbation responses across biological contexts presents a combinatorial challenge. The human genome encodes roughly 20,000 protein-coding genes, targetable through modalities such as small molecules, genetic perturbations, and biologics across cell types, tissues, and disease states. While perturbation screens, including Perturb-seq atlases [14, 41], chemical screens [53, 54], and largescale datasets such as Tahoe-100M [68], have profiled millions of cells, they sample a small fraction of possible biological conditions [44]. Extending measured responses to unobserved interventions, cell types, and mechanisms of action (MoAs) therefore requires predictive computational models [62]. 

A variety of computational strategies have been developed to address this problem. Latent-space models, including autoencoder frameworks such as scGen [32], CPA [33], and chemCPA [22], represent perturbation effects as vector shifts in learned spaces. Graph neural networks such as GEARS [43] and TxPert [64] propagate signals through biological priors, incorporating protein-protein interaction (PPI) networks [58] and gene ontology (GO) annotations [4]. Optimal transport (OT) frameworks such as CellOT [10] and CINEMA-OT [15] model distribution shifts while preserving cellular manifold structure. Single-cell foundation models pretrained on unperturbed atlases, such as scGPT [13], Geneformer [60], and scFoundation [20], adapt contextual gene representations to perturbation tasks. Cell2Sentence [29] and C2S-Scale [42] cast single-cell transcriptomics as sequence generation by converting expression profiles into rank-ordered gene token sequences. Additional architectures model cellular heterogeneity and distributions, including set-based models such as STATE [2], generative and diffusion frameworks such as PerturbGen [11] and X-Cell [63], and summary-statistic baselines such as Rhaister [57]. Reasoning-based models such as rbio-1 [24] use reinforcement learning with biological verifiers and are evaluated on question-answering benchmarks such as PerturbQA [65]. Together, these approaches reflect differing hypotheses regarding the principal determinants of predictive performance: training data scale and diversity [16, 68], domain-specific inductive biases [64], or model capacity [63]. 

However, independent evaluations demonstrate that many of these architectures fail to reliably outperform baselines on out-of-distribution data. Deep learning methods do not consistently outperform linear models [3, 30], while foundation model embeddings do not reliably surpass principal component analysis (PCA) [8]. Similarly, cell viability measurements predict small-molecule bioactivity benchmarks comparably to complex architectures [48], and summary statistics match the accuracy of virtual cell models on drug response prediction [57]. Furthermore, replicate agreement in perturbation experiments is often modest, particularly for weak perturbations, bounding the 

2 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
(a)<br>Cellular Context Perturbation Types Source (Response - Mean) = Residual Response Seq. Gene Tokenization Differential Expression<br>Tumor MicroEnvironment Chemical GENE1 GENE1 μ1 𝛿res,1 +DEG1<br>GENE2 GENE2 μ2 𝛿res,2 -DEG2<br>Cytokines Perturbation Effects<br>GENE3 GENE3 - μ3 = 𝛿res,3 +DEG3<br>Primary Cells<br>Clinical GENE4 GENE4 μ4 𝛿res,4 -DEG4<br>GENE5 GENE5 μ5 𝛿res,5 +DEG5<br>Cell Lines Genetic Observed vs Predicted<br>Biological Priors<br>564 M  Cells     + 0.5 T  Tokens       12  Datasets  BCL2L11   ─[functional]─►  BCL2<br>Knowledge Graph Sentence → BCL2L11   ─[functional]─►  BAX<br>+ 15K  Unique Perturbations       235  Cell-lines BCL2       ─[functional]─►  MCL1<br>(b)<br>DRUG GENETIC CYTOKINE CLINICAL<br>Pearson  Tahoe E.Bay SciPlex L1000 Nadig/Repl. VCC Norman Parse Dong TISCH BENCHMARK SCORE NORMALIZED RECOVERY<br>CellGemma .76 .56 .56 .73 .48 .25 .34 .43 .23 .28 .24 .38 .34 .15 .57 .45 .45 .60 .16 .74 .49 .55 .29 .16 .20 .29 .56 .47 .58 .53 .53 .28 0.426 0.489<br>TxPert .64 .40 .45 .24 .21 .16 .28 .24 .06 .07 .07 .28 .17 .13 .36 .26 .24 .31 .04 .47 .37 .45 .15 .08 .12 .17 .46 .35 .37 .38 0.250 0.308<br>MLP .48 .35 .37 .21 .14 .08 .19 .21 .05 .05 .05 .11 .10 .06 .18 .15 .11 .22 .01 .17 .14 .18 .11 .08 .09 .11 .38 .27 .31 .31 0.164 0.205<br>Rhaister .65 .70 .31 .25 .02 .39 .13 .33 .20 .25 .42 .54 .52 0.148 0.429<br>C2S-Scale 27B .25 .21 .21 .21 .11 .08 .09 .13 .02 .01 -.02 .05 .05 .02 .18 .10 .11 .17 -.00 .10 .07 .09 .10 .07 .05 .08 .43 .23 .35 .38 .24 .20 0.137 0.162<br>GEARS .39 .22 .25 .42 .05 .45 .38 .47 .05 .04 .06 .05 .23 .16 .16 .27 0.114 0.259<br>STATE-SE 600M .50 .27 .23 .24 .07 .07 .08 .12 .42 .32 .31 0.082 0.269<br>Tx1-3B .49 .27 .23 .23 .05 .06 .10 .06 .37 .39 .36 0.081 0.267<br>scGPT .10 .16 .13 .12 .03 .19 .19 .25 -.00 -.00 .00 .00 .16 .12 .14 .14 0.054 0.128<br>Mean Shift .56 .26 .29 .59 .30 .05 .08 .25 .08 .09 .09 .27 .15 .13 .48 .35 .34 .56 .11 .53 .45 .49 .20 .06 .16 .21 .39 .35 .47 .50 .23 .05 0.285 0.327<br>Upper Bound .96 .97 .98 .97 .82 .83 .81 .84 .81 .82 .83 .76 .82 .59 .91 .89 .90 .92 .92 .95 .91 .94 .82 .81 .81 .80 .82 .83 .87 .87 .87 .88 0.861 1.00<br>Held Out<br>Architecture mismatch<br>Modality mismatch<br>(c)<br>Genetic KD Screen Target ↔ Drug Concordance Small-Molecule Screen Surface GPNMB Induction GPNMB CAR T-Cell Killing<br>EPHA2 ↔ NVP-BHG712<br>SecondaryVehicle<br>PPARA ↔ Tesaglitazar NVP-BHG712<br>PIK3CB ↔ TGX-221<br>MMP2 ↔ Marimastat<br>BMPR1B ↔ DMH-1<br>CellGemma<br>Surface GPNMB Vehicle NVP-BHG712<br>…<br>…<br>Gene Tokens<br>2-5x compression<br>…<br>Standard Tokens<br>Expression Reconstruction Decoder<br>Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Cell Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Cell Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Pert+Cell Unseen Drug Unseen Cell Unseen Gene: HepG2 Unseen Gene: Jurkat Unseen Gene: K562 Unseen Gene: RPE1 Unseen Gene Both Genes Seen One Gene Seen Both Genes Unseen Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type Within-Study Cross-Study<br>UTD<br>Modal count<br>GPNMB CAR<br><!-- End of picture text -->

**Figure 1** _|_ **Overview of CellGemma. (a)** CellGemma receives a baseline cell sentence, a perturbation descriptor (a SMILES string for small molecules or a textual interactome sequence for genetic and cytokine targets), and biological priors. The model generates a signed residual response sequence of differentially expressed genes (DEGs) encoding deviations from the population mean effect. Dedicated gene-native tokens eliminate sub-word fragmentation, and an expression reconstruction decoder maps generated token sequences back to continuous expression profiles. Training on 564 million cells (500 billion tokens) combines pretraining on unperturbed single-cell atlases with fine-tuning across 10 perturbation datasets spanning small-molecule, genetic, cytokine, and clinical tumor microenvironment (TME) cohorts covering 235 cell lines. **(b)** Evaluation across 32 settings spanning small-molecule, genetic, cytokine, and clinical TME cohorts. Gray indicators mark settings unsupported by baseline models due to architectural or modality constraints. The rightmost columns show Benchmark Score (raw Pearson Δ averaged across all settings, with missing settings scored as zero) and Normalized Recovery (fraction of achievable signal recovered between control and empirical replicate agreement, averaged across applicable settings). **(c)** Prospective validation in GPNMB-low or -negative thyroid carcinoma (Section 3): target–drug concordance across virtual genetic and small-molecule screens prioritizes candidate antigen modulators led by EPHA2–NVP-BHG712, inducing cell-surface GPNMB expression and sensitizing select tumor cells to GPNMB CAR T cell killing. 

3 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

achievable prediction accuracy [52]. Although controlled evaluations indicate that foundation models can provide performance gains in specific settings [12, 34], these findings collectively highlight a central challenge for the field [26], as existing models frequently fail to capture biological signal beyond the population mean response (for example, the mean transcriptional shift for a perturbation averaged across all cell lines, donors, or cell types in which it was measured). Population-mean baselines succeed in part because shared transcriptional programs, such as cellular stress or metabolic responses, account for a portion of expression variance across cells. However, therapeutic applications also depend on the cell-specific residual, representing the deviation of an individual cell’s response from the population mean. Variations in drug sensitivity and pathway activation reflect underlying cellular identity, epigenetic state, and microenvironmental context [23, 50]. 

Here, we introduce CellGemma, an autoregressive foundation model that predicts transcriptional responses through residual perturbation modeling (Figure 1). CellGemma is built on the Gemma 4 architecture [59] with 4.5B effective parameters (Figure M.1). The model takes as input a cell’s baseline transcriptional state, represented as a rank-ordered cell sentence [29, 42], together with a perturbation descriptor (a SMILES string for small molecules, or a textual interactome sequence capturing functional network context for gene-defined targets such as CRISPR perturbations and cytokines) and an empirical population reference prior. It generates a residual response sequence, a signed, alternating gene token sequence encoding how an individual cell’s transcriptomic response deviates from the population-mean effect. By decomposing the prediction into a population-level prior and a cell-specific residual, CellGemma focuses model capacity on the biological variation that distinguishes individual cellular responses. 

To support this formulation, we introduce three technical components. Gene-native tokenization extends the Gemma vocabulary with 19,881 dedicated protein-coding gene tokens, eliminating the sub-word fragmentation of gene symbols in standard language models and compressing sequence length. An expression reconstruction decoder with non-negative exponential bounding maps rankordered token sequences to continuous expression profiles with an asymmetric loss that penalizes effect-magnitude overprediction. Finally, biological priors derived from PPI networks [58] provide the model with known functional relationships among genes. 

CellGemma is trained on approximately 564 million single-cell transcriptomic profiles, comprising 500 billion tokens, including fine-tuning across 10 perturbation datasets spanning four categories of biological intervention: small-molecule, genetic, cytokine, and clinical. These encompass smallmolecule chemical screens [53, 54, 57, 68], genome-scale CRISPR perturbations [35, 36, 41, 44], immune cytokine stimulations [15, 37], and clinical tumor microenvironment cohorts profiling responses to cancer immunotherapy and targeted treatments [18]. Prior approaches have generally been restricted to one or two perturbation types across a narrow range of cell lines. In contrast, CellGemma unifies all four perturbation classes within a single architecture, spanning 235 cell lines across 20 tissues and disease states. This coverage extends across the translational spectrum, from controlled _in vitro_ cancer cell lines and _ex vivo_ primary human immune cells to _in vivo_ patient tumor biopsies. The residual formulation directs model capacity toward cell-specific biology rather than recapitulating population-level averages. 

We evaluate CellGemma across seven generalization regimes and 32 evaluation settings spanning 10 perturbation benchmarks, covering unseen cellular contexts, novel MoA classes, and combinatorial interactions where both target genes are withheld from training. Normalizing scores against empirical replicate agreement on Pearson Δ, CellGemma recovers 49% of achievable biological signal across all 32 settings, compared to 33% for the mean-shift baseline with no cell-specific information. None of the seven published deep-learning or foundation models exceeds this mean-shift baseline on average (led by TxPert at 31%), and while the summary-statistic baseline Rhaister exceeds the mean-shift 

4 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

baseline on the 13 seen-perturbation settings where it can be applied (43% versus 38% for mean-shift, and 51% for CellGemma), it cannot generalize to unseen perturbations, genetic screens, or clinical cohorts. CellGemma is the only method that covers all 32 settings and surpasses the mean-shift baseline on every one measured by Pearson Δ. These results demonstrate that residual perturbation modeling in CellGemma enables foundation models to reliably predict cell-specific responses across diverse biological interventions [3, 48, 57]. 

Beyond computational benchmarks, we validate CellGemma’s predictions prospectively in an experimental setting involving perturbations absent from the training data. Specifically, we deploy CellGemma to combine genome-wide genetic and 15,000-compound pharmacological virtual screens in GPNMB-low or -negative thyroid carcinoma cell lines (B-CPAP, IHH-4, and TPC-1) to identify modulators of GPNMB, a surface antigen targeted by chimeric antigen receptor (CAR) T cell immunotherapy (Figure 1c). From the top ten target–drug concordance leads across the genetic and chemical screens, we selected five compounds spanning distinct annotated target classes for experimental testing (NVP-BHG712, tesaglitazar, TGX-221, marimastat, and DMH-1). Experimentally, NVP-BHG712 induces concentration-dependent surface GPNMB expression across all three thyroid lines and enhances GPNMB CAR T cell killing in B-CPAP and IHH-4, while marimastat and DMH-1 selectively increase surface GPNMB and CAR T cell activity in B-CPAP. Together, these results demonstrate that CellGemma’s predictions translate from perturbation benchmarks to actionable biology. 

### **2. Results** 

#### **2.1. Defining Generalization Across Perturbation Regimes** 

Generalization in perturbation prediction depends on what is withheld during training. Testing an unseen pair of an observed drug and cell line differs from testing an unobserved mechanism of action, yet both are often reported as unseen perturbations. We organize our evaluation regimes by the specific factors withheld at test time. When both perturbation and cellular context appear in training but never together ( _unseen pair_ ), the model must integrate learned interactions between them. Withholding the cellular context tests transfer of known perturbations to new cell lines or types. Conversely, withholding the perturbation tests generalization to new interventions. Because new compounds can share pathways with training data, we also withhold entire MoAs. For multi-gene perturbations, we test pairs where both, one, or neither gene was observed in training. Finally, we evaluate transfer across donors and patient cohorts. Explicit regimes prevent information leakage across random splits. For example, withholding a kinase inhibitor while retaining its analogues in training can leak pathway information and inflate apparent generalization. 

We evaluate these regimes across four drug, three genetic, two cytokine, and one clinical dataset, spanning _in vitro_ cell lines and _in vivo_ patient cohorts (seven regimes, 10 datasets, 32 settings). Because CellGemma trains jointly across all 10 datasets, holdout splits are harmonized across co-trained screens by canonical chemical structure, perturbation modality, target gene symbol, and cellular context so that perturbations held out for evaluation do not appear in another dataset’s training split (Section M.2.3). At evaluation, CellGemma predicts solely from unperturbed control cells and training-derived priors ( **Δ**<sup>¯</sup> ), and all benchmark metrics compare unordered condition-level distributions or population means rather than paired cell residuals (Sections M.2.2 and M.3.3). 

Architectural and modality constraints prevent most benchmarked methods from running across all settings. Methods coupling a cell embedder ( _e.g._ , STATE-SE or Tx1-3B) with a STATE-ST prediction head encode perturbations as one-hot vectors, preventing unseen perturbation prediction. Modality restrictions also apply: GEARS requires gene interaction graphs, and scGPT requires genetic/cytokine targets. In contrast, text conditioning enables CellGemma and C2S-Scale to 

5 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

evaluate all 32 settings, whereas specialized architectures cover between 11 and 30. Because the eight baselines overlap simultaneously on only six cytokine settings, benchmark claims rest on paired comparisons on shared splits. Averaging across differing subsets compares non-equivalent tasks. 

#### **2.2. Performance in Diverse Biological Contexts** 

We evaluate predictions across two metric families, reporting both to analyze where they diverge. Magnitude and direction metrics, comprising Pearson correlation on differentially expressed genes (DEGs; Pearson Δ), DEG _𝑅_<sup>2</sup> , and the Spearman rank correlation of predicted versus observed log fold changes over significant DEGs, computed from differential-expression output (DE Spearman LFC), measure agreement in expression shift sign and scale. Ranking metrics (receiver operating characteristic area under the curve [ROC-AUC ], precision-recall area under the curve [PR-AUC ], significance recall, and gene-set overlap) assess responsive gene identification independent of predicted magnitude. 

Comparing methods across this benchmark introduces two challenges. First, architectural and modality constraints restrict published models to between 11 and 30 of the 32 settings (Section 2.1). Second, experimental signal ceilings vary across datasets (from 0.59 on L1000 to 0.98 on Norman), making raw metric values incomparable across assays. We address variable ceilings with two aggregate scores. Normalized Recovery measures the fraction of achievable signal recovered, scaling from zero to one, averaged only over settings where a method can run. This isolates modeling accuracy from architectural coverage. Benchmark Score averages performance across all 32 settings while assigning zero to unsupported tasks, explicitly penalizing restricted coverage. Because assigning zero places unsupported splits below the 0.50 chance level on bounded metrics like ROC-AUC, Normalized Recovery serves as our primary measure of modeling fidelity, whereas Benchmark Score summarizes unified coverage. We also benchmark against the mean-shift baseline, defined as the population-average expression shift from control. 

We evaluate eight competing methods spanning four architectural classes alongside the mean-shift baseline, all scaled to the full transcriptome: (i) single-cell foundation models, represented by the autoregressive C2S-Scale 27B [42] (which demonstrated superior scaling and perturbation accuracy over encoder foundation models including Geneformer [60], scFoundation [20], and scGPT [13]) alongside scGPT retained as the canonical masked-expression encoder; (ii) distributional models optimizing Maximum Mean Discrepancy (MMD) across single-cell profiles, comprising Tx1-3B [16] and STATE-SE 600M [2] coupled with a STATE-ST set-transformer head; (iii) prior-network and conditional chemical and genetic models, including TxPert [64], GEARS [43], and a full-transcriptome multilayer perceptron (MLP) conditioned on 2,560-bit Morgan fingerprints for small molecules and ESM-2 embeddings for genetic and cytokine targets; and (iv) linear decomposition baselines, represented by the alternating least squares (ALS) decomposition Rhaister [57] and the empirical mean-shift baseline. On combinatorial genetic screens, the baseline sums the two single-perturbation mean shifts when both targets are observed during training [3]. To ensure fair comparison, all models were retrained within a standardized framework on the shared 19,881 gene vocabulary without HVG filtering, evaluated on identical splits. For models with pretrained upstream encoders (Tx1-3B, STATE-SE 600M, scGPT), we freeze published encoder weights and retrain downstream prediction heads. For end-to-end models (TxPert, GEARS, C2S-Scale 27B, Rhaister, MLP), we retrain fully on our training partitions. Setting-level scores appear in Figures 1 to 3, with implementation details in Section M.3.2. 

On Pearson Δ, CellGemma recovers 48.9% of achievable signal averaged across all 32 settings (Figure 1b, Figure 3a; Table A.9), compared to 32.7% for the mean-shift baseline. The strongest published generalist model, TxPert, recovers 30.8% across its 30 applicable settings, falling below mean shift. 

6 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

###### **(a)** 



<!-- Start of picture text -->
DRUG GENETIC CYTOKINE CLINICAL<br>DEG R² (k=20) Tahoe E.Bay SciPlex L1000 Nadig/Repl. VCC Norman Parse Dong TISCH BENCHMARK SCORE NORMALIZED RECOVERY<br>CellGemma .96 .85 .67 .89 .89 .83 .85 .86 .86 .86 .85 .61 .57 .36 .91 .96 .95 .92 .80 .93 .91 .93 .88 .84 .91 .95 .86 .80 .90 .90 .65 .22 0.818 0.466<br>TxPert .91 .84 .65 .25 .71 .80 .83 .60 .60 .64 .64 .32 .24 -.03 .91 .90 .90 .90 .77 .84 .87 .90 .77 .72 .73 .85 .91 .62 .91 .85 0.668 -0.011<br>C2S-Scale 27B .75 .62 .46 .52 .68 .76 .73 .60 .59 .61 .56 .25 .33 .25 .76 .92 .82 .78 .76 .75 .79 .82 .72 .72 .77 .79 .87 .56 .82 .77 .28 .18 0.643 -0.217<br>MLP .89 .86 .67 .38 .50 .62 .49 .46 .65 .66 .69 .32 .33 .16 .79 .88 .76 .83 .40 .47 .51 .61 .70 .72 .68 .73 .82 .65 .82 .74 0.587 -0.492<br>GEARS .85 .93 .93 .86 .77 .84 .88 .92 .68 .69 .67 .68 .75 .53 .81 .80 0.393 0.043<br>Rhaister .91 .88 .88 .86 .79 .59 .36 .92 .91 .92 .77 .94 .96 0.334 0.516<br>STATE-SE 600M .90 .48 .89 .67 .72 .60 .62 .73 .94 .92 .91 0.262 -0.034<br>Tx1-3B .91 .44 .87 .56 .44 .55 .54 .59 .92 .86 .89 0.236 -0.390<br>scGPT -.71 -.75 -.75 -.65 -.62 -.90 -.80 -.79 -.84 -.81 -.80 -.75 -.69 -.58 -.45 -.66 0.000 -7.891<br>Mean Shift .93 .83 .59 .89 .89 .83 .87 .88 .80 .81 .82 .46 .38 .32 .85 .93 .92 .89 .77 .90 .90 .91 .88 .85 .91 .92 .93 .75 .93 .96 .59 .33 0.794 0.389<br>Upper Bound 1.0 1.0 1.0 1.0 .99 .99 .99 .99 .99 .99 1.0 .95 .96 .97 .99 1.0 1.0 .99 1.0 1.0 1.0 1.0 .99 .99 .99 .99 1.0 .99 1.0 1.0 .93 .97 0.990 1.00<br>DEG R² (k=100)<br>CellGemma .97 .92 .82 .93 .93 .90 .90 .89 .92 .92 .91 .62 .60 .38 .93 .96 .97 .95 .92 .96 .96 .95 .92 .91 .94 .96 .89 .87 .93 .93 .72 .40 0.865 0.390<br>C2S-Scale 27B .81 .74 .65 .66 .75 .79 .76 .68 .67 .68 .67 .30 .38 .31 .83 .93 .85 .84 .91 .85 .87 .86 .75 .76 .78 .81 .91 .79 .88 .88 .41 .33 0.722 -0.624<br>TxPert .95 .92 .80 .41 .81 .85 .87 .70 .69 .71 .73 .30 .20 -.18 .90 .89 .93 .88 .91 .94 .94 .93 .80 .78 .78 .89 .95 .79 .94 .93 0.721 -0.303<br>MLP .94 .92 .80 .50 .65 .65 .63 .57 .74 .77 .79 .31 .33 .10 .78 .88 .82 .82 .51 .64 .63 .61 .76 .77 .73 .79 .84 .73 .82 .77 0.643 -1.170<br>GEARS .88 .94 .96 .90 .91 .94 .94 .94 .71 .72 .69 .71 .90 .77 .91 .93 0.430 -0.249<br>Rhaister .94 .92 .92 .86 .87 .60 .38 .96 .94 .95 .92 .96 .98 0.350 0.448<br>STATE-SE 600M .94 .58 .91 .72 .80 .64 .69 .83 .95 .92 .94 0.279 -0.462<br>Tx1-3B .94 .55 .91 .64 .57 .59 .59 .69 .94 .91 .94 0.258 -0.966<br>scGPT -.70 -.69 -.73 -.71 -.74 -.87 -.73 -.87 -.80 -.79 -.77 -.77 -.37 -.49 -.62 -.54 0.000 -15.645<br>Mean Shift .95 .90 .76 .93 .92 .90 .91 .90 .89 .90 .90 .49 .45 .39 .89 .95 .96 .93 .91 .96 .95 .94 .93 .92 .93 .95 .95 .85 .95 .98 .67 .53 0.854 0.352<br>Upper Bound 1.0 1.0 1.0 1.0 .99 .99 1.0 .99 .99 .99 1.0 .98 .97 .98 1.0 1.0 1.0 1.0 1.0 1.0 1.0 1.0 .99 .99 .99 .99 1.0 .99 1.0 1.0 .94 .97 0.992 1.00<br>ROC-AUC<br>C2S-Scale 27B .66 .67 .67 .67 .61 .62 .67 .64 .57 .60 .58 .51 .50 .45 .58 .63 .59 .59 .54 .64 .61 .61 .66 .65 .67 .65 .90 .75 .77 .80 .68 .60 0.635 0.289<br>MLP .64 .62 .63 .66 .63 .65 .68 .65 .51 .53 .48 .48 .49 .58 .66 .66 .66 .68 .49 .70 .65 .69 .63 .64 .65 .65 .91 .82 .86 .76 0.605 0.311<br>CellGemma .49 .51 .52 .64 .55 .59 .47 .59 .55 .58 .58 .60 .59 .59 .54 .49 .51 .55 .49 .69 .55 .54 .55 .53 .44 .59 .49 .60 .52 .64 .39 .40 0.544 0.093<br>TxPert .45 .43 .43 .51 .39 .45 .33 .44 .51 .55 .50 .48 .54 .56 .54 .55 .54 .50 .52 .34 .33 .32 .46 .46 .49 .49 .37 .33 .46 .43 0.427 -0.094<br>scGPT .74 .75 .69 .75 .57 .73 .70 .79 .50 .50 .50 .50 .85 .85 .83 .82 0.346 0.408<br>Tx1-3B .65 .67 .66 .69 .53 .63 .65 .66 .80 .85 .81 0.238 0.400<br>Rhaister .56 .66 .56 .58 .50 .62 .59 .55 .54 .56 .56 .59 .60 0.234 0.165<br>STATE-SE 600M .65 .68 .65 .68 .51 .63 .65 .62 .80 .83 .77 0.233 0.374<br>GEARS .35 .31 .35 .34 .39 .29 .33 .29 .56 .56 .57 .60 .43 .42 .40 .42 0.206 -0.196<br>Mean Shift .57 .46 .46 .60 .57 .53 .43 .57 .53 .49 .51 .59 .58 .62 .53 .45 .47 .54 .46 .66 .58 .52 .54 .44 .52 .55 .52 .53 .57 .59 .49 .49 0.530 0.063<br>Upper Bound .95 .94 .95 .94 .97 .96 .98 .96 .96 .96 .97 .93 .94 .94 .94 .94 .93 .94 .93 .97 .94 .97 .97 .97 .97 .97 .99 .99 .99 .99 .98 .97 0.960 1.00<br>Held Out<br>Architecture mismatch<br>Modality mismatch<br>(b) Unseen Pert. x Cell Unseen Context Unseen Donor Unseen Study Unseen Perturbagen Unseen Mechanism Unseen Gene Pair<br>Cell Type A Cell Type B Study A Study B<br>Both Seen<br>One Seen<br>Both Unseen<br>Contexts Contexts Donors Samples Contexts Contexts Two Genes<br>D CY 6/32 D CY CL 6/32 CY 2/32 CL 1/32 D CY G 11/32 D 3/32 G 3/32<br>Seen in Training Withheld, Must Be Predicted D: Drug     CY: Cytokine     G: Genetic     CL: Clinical<br>Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Cell Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Cell Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Pert+Cell Unseen Drug Unseen Cell Unseen Gene: HepG2 Unseen Gene: Jurkat Unseen Gene: K562 Unseen Gene: RPE1 Unseen Gene Both Genes Seen One Gene Seen Both Genes Unseen Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type Within-Study Cross-Study<br>Perturbagens Perturbagens Perturbagens Cell Types Perturbagens Perturbagens Pair Variants<br><!-- End of picture text -->

**Figure 2** _|_ **Benchmark framework and aggregated performance. (a)** Raw scores across primary metrics DEG _𝑅_<sup>2</sup> at _𝑘_ =20 _,_ 100 and ROC-AUC; Pearson Δ in Figure 1, with Benchmark Score and Normalized Recovery at right; gray or hatched tiles indicate architectural or modality incompatibility. On DEG _𝑅_<sup>2</sup> ( _𝑘_ =20), all deep-learning and foundation models except GEARS average below the unperturbed control (worse than predicting no change), whereas the summary-statistic baseline Rhaister is restricted to 13 seen-perturbation settings (where CellGemma outperforms it head-to-head: 0.563 _vs._ 0.516 at _𝑘_ = 20, and 0.501 _vs._ 0.448 at _𝑘_ = 100). Ranking-based methods partially recover on ROC-AUC, reflecting an advantage in gene-set discrimination over magnitude prediction, whereas CellGemma is the only broad-coverage model that surpasses the mean-shift baseline across all four primary metrics. **(b)** Seven generalization regimes ordered by test-time withholding (teal: observed in training; coral: withheld), progressing left to right from unseen perturbation–cell line pairs to dual-gene perturbations with both targets unseen. Labels denote modalities (D: small-molecule, CY: cytokine, G: genetic, CL: clinical) and each regime’s share of the 32 settings. 

7 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
(a)<br>Pearson  DEG R² (k=20) DEG R² (k=100)<br>CellGemma 0.489 0.466 0.390<br>Rhaister 0.429 0.516 0.448<br>Mean Shift 0.327 0.389 0.352<br>TxPert 0.308 -0.011 -0.303<br>STATE-SE 600M 0.269 -0.034 -0.462<br>Tx1-3B 0.267 -0.390 -0.966<br>GEARS 0.259 0.043 -0.249<br>MLP 0.205 -0.492 -1.170<br>C2S-Scale 27B 0.162 -0.217 -0.624<br>scGPT 0.128 -7.891 -15.645<br>Control Cell 0.000 0.000 0.000<br>DE Spearman LFC ROC-AUC Overlap @ 100<br>CellGemma 0.670 0.093 0.192<br>Rhaister 0.600 0.165 0.189<br>Mean Shift 0.470 0.063 0.141<br>TxPert 0.565 -0.094 0.103<br>STATE-SE 600M 0.369 0.374 0.044<br>Tx1-3B 0.380 0.400 0.055<br>GEARS 0.510 -0.196 0.077<br>MLP 0.221 0.311 0.037<br>C2S-Scale 27B 0.190 0.289 0.142<br>scGPT 0.452 0.408 0.060<br>Control Cell 0.000 0.000 0.000<br>0.0 0.5 1.0 0.0 0.5 1.0 0.0 0.5 1.0<br>Normalized perturbation response recovery Normalized perturbation response recovery Normalized perturbation response recovery<br>Below the unperturbed control Between control and mean-shift baseline Above the mean-shift baseline Mean-shift baseline Non-learned reference<br>(b)<br>CellGemma C2S-Scale 27B TxPert GEARS MLP Tx1-3B STATE-SE 600M Rhaister<br>Unperturbed<br>Observed<br>UMAP 1 UMAP 1 UMAP 1 UMAP 1 UMAP 1 UMAP 1 UMAP 1 UMAP 1<br>UMAP 2<br><!-- End of picture text -->

**Figure 3** _|_ **CellGemma recovers biological signal that other methods do not resolve. (a)** Each dot indicates a method’s Normalized Recovery averaged across applicable settings, scaled from zero (unperturbed control; predicting no change) to one (empirical upper bound). The dashed vertical line marks the mean-shift baseline, and open circles denote non-learned references. Shading distinguishes predictions worse than no change (below control), no value beyond lookup (between control and mean shift), and genuine cell-specific signal recovery (above mean shift). On magnitude metrics (Pearson Δ, DEG _𝑅_<sup>2</sup> ), all seven published deeplearning and foundation models fall below the mean-shift baseline; only CellGemma (across all 32 settings) and the seen-perturbation summary-statistic baseline Rhaister (restricted to 13 seen-perturbation settings) surpass the mean-shift reference. On ranking metrics such as ROC-AUC, the ordering partially inverts, reflecting an advantage in gene-set discrimination over magnitude prediction (Section 2.2). **(b)** Uniform Manifold Approximation and Projection (UMAP) embeddings of predicted versus observed perturbation responses on the Parse cytokine dataset, the only perturbation modality compatible with all benchmarked architectures. Each panel plots unperturbed control cells (gray), observed perturbed cells (yellow), and model-predicted cells (colored). CellGemma produces clear separation between perturbed and control populations, whereas other methods show partial or negligible separation. 

The only baseline exceeding the mean-shift average on its supported subset is Rhaister [57], which recovers 42.9% across its 13 seen-perturbation settings (compared to 37.5% for mean shift and 50.5% for CellGemma on the same subset). However, because Rhaister cannot evaluate unseen compounds, unseen MoAs, genetic perturbations, or clinical cohorts, its Benchmark Score across all 32 settings is 0.148, trailing CellGemma (0.426), mean shift (0.285), and TxPert (0.250). Measured by Pearson Δ, CellGemma exceeds the mean-shift baseline on all 32 individual settings (100%), whereas Rhaister exceeds it on 12 of 13 settings (92%), TxPert on 10 of 30 (33%), and GEARS on 0 of 16 (0%). Across all 32 settings, all seven learned neural and foundation models average below the mean-shift 

8 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

reference. Under the convention of recent evaluation frameworks [3], where the mean-shift baseline defines zero, every learned baseline scores negative. 

Restricting evaluations to matched settings where both models can run, CellGemma outperforms every published neural and foundation baseline on every shared setting, achieving a 1.00 pairwise win rate across 146 comparisons on Pearson Δ Normalized Recovery. Against Rhaister across its 13 applicable settings (raw Pearson Δ), CellGemma wins 10, ties 1 (Parse PBMC unseen donor, 0.200 _vs._ 0.200), and trails on 2 seen-perturbation interpolation splits (LINCS L1000 unseen pert./cell, 0.375 _vs._ 0.392; Parse PBMC unseen pert./cell, 0.295 _vs._ 0.334), leading Rhaister overall on this subset (50.5% _vs._ 42.9%). On the six cytokine settings where all nine methods can be evaluated simultaneously (unseen-perturbation/cell, unseen-donor, and unseen-cell-type in PBMCs across Parse and Dong), CellGemma recovers 48.7% of achievable signal, surpassing Rhaister (44.7%), mean shift (37.5%), and all published deep-learning models, none of which exceeds 32.5% (TxPert). 

Performance divergences between magnitude and ranking metrics are highlighted in Figure 2a and Figure 3a across DEG _𝑅_<sup>2</sup> at _𝑘_ = 20 _,_ 100 (accuracy of predicted LFC magnitudes on the most responsive genes) and ROC-AUC on DEG calling. On DEG _𝑅_<sup>2</sup> ( _𝑘_ = 20), every published deeplearning and foundation model falls below the mean-shift baseline, and six of seven score below the unperturbed control, indicating that top-gene magnitude predictions are worse than predicting zero change. While Rhaister reaches a conditional DEG _𝑅_<sup>2</sup> Normalized Recovery of 0.516 at _𝑘_ = 20 and 0.448 at _𝑘_ = 100 on its 13 seen-perturbation settings (appearing above CellGemma’s 32-setting global averages of 0.466 and 0.390 due to the exclusion of 19 harder unseen-perturbation, genetic, and clinical splits), CellGemma outperforms Rhaister on those matched settings (0.563 _vs._ 0.516 at _𝑘_ = 20, and 0.501 _vs._ 0.448 at _𝑘_ = 100, Figure 2a; per-setting values in Table A.10) and across the full 32-setting Benchmark Score (0.818 _vs._ 0.334 at _𝑘_ = 20; 0.865 _vs._ 0.350 at _𝑘_ = 100). Thus, across all primary magnitude and directional metrics (Pearson Δ, DEG _𝑅_<sup>2</sup> at _𝑘_ = 20 _,_ 100), CellGemma is the only generalizable model that surpasses the mean-shift baseline globally and beats every competing method on matched evaluation subsets. UMAP embeddings on Parse cytokines (Figure 3b) confirm this separation: CellGemma distinctly resolves perturbed cells from controls, whereas competing architectures produce overlapping populations. 

Across the 19-metric suite, CellGemma ranks first in Benchmark Score (and first in Normalized Recovery among broad-coverage models) on 13 of 19 metrics. These include all seven magnitude and directional metrics (Pearson Δ, DEG _𝑅_<sup>2</sup> at _𝑘_ = 10 _,_ 20 _,_ 50 _,_ 100, DE Spearman LFC, and direction match), top- _𝑘_ overlap (Overlap@50 and Overlap@100), and all four distributional fidelity metrics (DEG MMD and 1-Wasserstein distance at _𝑘_ = 20 _,_ 100). The six remaining metrics (significance recall, PR-AUC, ROC-AUC, and Overlap at 200, 500, and _𝑁_ ) are broad ranking measures where dense continuous predictors hold an advantage without needing calibrated expression magnitudes. Because CellGemma outputs an explicit ranked subset through its autoregressive formulation, it is penalized on genome-wide ranking while leading on the most responsive genes, where precision on top biological targets matters more than genome-wide discrimination. Our primary claims rest on magnitude, direction, and distributional metrics where biological signal is directly assessed; we report both families for completeness in Tables A.9 to A.20. Controlled ablations isolating the contributions of the residual formulation, STRING knowledge-graph conditioning, and the asymmetric expression reconstruction decoder are reported in Supplementary Section A.3.2 (Figures A.8 to A.10; Tables A.4 to A.8). 

#### **2.3. Scaling Data Volume and Data Diversity** 

A central question for perturbation foundation models is what to scale. Holding CellGemma fixed, we asked two questions. First, how much does performance depend on the _volume_ of training data? 

9 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
All settings Chemical Genetic Cytokine (Parse) Clinical<br>0.60 0.60 0.60 0.60 0.60<br>0.45 0.45 0.45 Mean shift 0.45 0.45<br>GEARS<br>0.30 Mean shift 0.30 0.30 0.30 0.30<br>TxPert Mean shiftTxPert Rhaister C2S-Scale 27B<br>0.15 0.15 0.15 0.15 Mean shift 0.15 Mean shift<br>0.00 0.00 0.00 0.00 0.00<br>0.60 0.60 0.60 0.60 0.60<br>Mean shift<br>0.45 0.45 0.45 0.45 0.45<br>Rhaister Rhaister GEARS<br>Mean shift Rhaister<br>0.30 0.30 Mean shift 0.30 0.30 0.30 C2S-Scale 27B<br>Mean shift<br>Mean shift<br>0.15 0.15 0.15 0.15 0.15<br>5% 10% 25% 100% 5% 10% 25% 100% 5% 10% 25% 100% 5% 10% 25% 100% 5% 10% 25% 100%<br>Fraction of training data Fraction of training data Fraction of training data Fraction of training data Fraction of training data<br>CellGemma (random subsample) CellGemma (perturbation subsample) CellGemma (cell-line subsample) Best baseline, 100% of the data<br>Benchmark Score<br>Normalized Recovery<br><!-- End of picture text -->

**Figure 4** _|_ **Breadth of training data matters more than its volume.** CellGemma trained on 5%, 10%, 25% or 100% of the training mixture, subsampled at random (blue; fewer observations of every perturbation and context), by perturbation (red; fewer distinct perturbations) or by cell line (green; fewer cellular contexts). Models evaluated at each data fraction were trained with identical optimization steps and compute budgets, with the full 100% model shared across all three subsampling regimes. (top) Benchmark Score, and (bottom) Normalized Recovery, across all 32 held-out settings and by modality. Solid gray line: the strongest published baseline in each panel, trained on 100% of the data. Dashed yellow line: the mean-shift reference. The cytokine panel shows Parse only, the one cytokine dataset that both breadth studies subsampled as intended (Dong was subsampled uniformly in both). Dashed curves (perturbation study, clinical; cell-line study, genetic) contain only uniformly subsampled datasets. 

Second, at a matched volume, does it matter _which_ data are removed? We trained CellGemma on 5%, 10%, and 25% of the training mixture, drawn in three ways, and compared each run with the model trained on all of it (100%). A _random_ subsample keeps every perturbation and every cell line but observes each less often; it reduces depth. A _perturbation_ subsample keeps fewer distinct perturbations, and a _cell-line_ subsample keeps fewer cellular contexts; both reduce breadth. Every run at a given fraction used the same number of optimization steps and the same compute (from 6 _._ 9 _×_ 10<sup>19</sup> floating-point operations (FLOPs) at 5% to 1 _._ 3 _×_ 10<sup>21</sup> at 100%), and all were evaluated on the same 32 held-out settings (Figure 4; Supplementary Figure A.7). 

**Depth saturates early.** Random subsampling cost little. With 5% of the data, CellGemma reached a Normalized Recovery of 0.453 (Benchmark Score 0.395). That is already above every baseline trained on the full data: the strongest were Rhaister (Normalized Recovery 0.429 across its 13 supported seen-perturbation splits) and TxPert (Benchmark Score 0.250). A 20-fold increase in data then raised Normalized Recovery by only 0.036, to 0.489 (Benchmark Score 0.426). In the chemical modality the curve was flat: 0.477 at 5% against 0.474 at 100%. So most of what CellGemma learns from repeated observations of the same perturbations in the same contexts is available early. 

**Breadth does not saturate.** Removing whole perturbations was markedly more harmful than removing the same amount of data at random. At 5%, the perturbation subsample reached 0.416, below Rhaister, against 0.453 for the random subsample. It matched Rhaister only at 10% (0.430). Restricted to the 26 settings where perturbation subsampling was possible, the gap to the random subsample was 0.051 at 5%, 0.038 at 10% and 0.020 at 25%. Only the full data closed it. The effect was largest for genetic perturbations. There, the 5% perturbation subsample (0.441) fell below 

10 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

even the mean-shift reference (0.457), while the random subsample (0.519) stayed well above it. Specifically, because seven of the eight genetic settings evaluate unseen genetic perturbations where the perturbation mean is withheld for all models and prompts condition solely on the shared cell-line mean (Section M.1.1), this gap reflects representation learning from perturbation diversity rather than prompt-prior availability. 

Removing cellular contexts showed the same pattern. Averaged over all 32 settings, the cell-line subsample was close to the random subsample (0.448 against 0.453 at 5%). However, this average is diluted: 14 of the 32 settings come from datasets with too few cell lines to subsample, and these were subsampled uniformly (Section M.3.4). On the 18 settings where cell lines could be withheld, the cell-line subsample trailed the random subsample at every fraction (0.407, 0.418 and 0.424 against 0.435, 0.441 and 0.443). On the clinical TISCH settings, where contexts are patient tumors, the gap even widened with data, from 0.027 at 5% to 0.045 at 25%. Together, these results show that at a matched number of tokens and matched compute, data spanning more perturbations and more contexts carry information that more observations of the same conditions do not provide. The loss curves point the same way (Supplementary Figure A.6). Random subsampling follows the full-data loss curve, whereas breadth-restricted subsamples reach lower loss at the same compute but generalize worse. Their narrower data are easier to fit, not more informative. 

On Parse cytokine responses, CellGemma reached a Normalized Recovery of 0.290 across all four splits (including zero-shot unseen perturbations) against 0.320 for Rhaister evaluated on its three supported seen-perturbation splits. By Benchmark Score, it beat Rhaister: 0.236 against 0.195 with the full data, and at every fraction of the random subsample (0.216 at 5%). More data improved performance in all three studies. At 5%, Normalized Recovery was 0.266 for the random subsample, 0.240 for the perturbation subsample and 0.218 for the cell-line subsample. This study investigates scaling training data volume and diversity rather than parameter count. 

### **3. Nomination of GPNMB Modulators for CAR T Cell Therapy** 

To evaluate whether CellGemma’s predictions translate beyond computational benchmarks, we asked whether CellGemma simulated screens could guide interventions to understand and manipulate tumor-associated targets for cellular immunotherapy. Recent studies have demonstrated the clinical and preclinical potential of GPNMB CAR T cells across a variety of malignancies [7, 47, 67]. We hypothesized that perturbations that increase GPNMB expression in tumors with low or undetectable surface GPNMB may enable their susceptibility to GPNMB CAR T cells (Figure 5a). We used CellGemma’s capacity to predict both genetic and pharmacological perturbation responses to nominate candidate modulators of GPNMB as well as compounds predicted to increase its expression. 

**Virtual genetic and pharmacologic perturbation screens prioritize candidates to modulate GPNMB** We recently characterized GPNMB expression in multiple thyroid carcinoma cell lines and found that differences in surface antigen abundance were associated with GPNMB CAR T cell functional activity. Here, we evaluated baseline surface GPNMB using an antibody incorporating the CR011 variable regions that form the scFv of our GPNMB CAR. Consistent with our previous observations, FTC-133 showed readily detectable surface GPNMB staining, whereas B-CPAP, IHH-4, and TPC-1 showed little or no detectable staining under these conditions (Figure 5b). We therefore selected these three lines to investigate whether pharmacological modulation could increase surface GPNMB and enhance GPNMB CAR T cell activity. 

Leveraging CellGemma’s ability to model both genetic and chemical perturbations within a single framework, we performed complementary virtual screens in each of the three GPNMB-low or - 

11 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
(a) Baseline After perturbation (b)<br>FTC-133 B-CPAP<br>CAR T cell Secondary R1<br>CAR CAR T cell<br>Secondary R2<br>CR011 R1<br>GPNMB CR011 R2<br>IHH-4 TPC-1<br>Tumor cell Primed tumor cell<br>Secondary R1<br>Secondary R2<br>CellGemma-guided perturbation<br>CR011 R1<br>Low surface GPNMB Increased surface GPNMB<br>Limited CAR T-cell killing Enhanced CAR T-cell killing CR011 R2<br>GPNMB<br>(c)<br>Virtual genetic screen Virtual compound screen<br>19,880 gene knockdowns Target ↔ Drug Concordance 15,000 compounds<br>#1  EPHA2 ↔ NVP-BHG712<br>B-CPAP JARID2, SOX2, NF1<br>× No inhibitor<br>#2  PPARA ↔ Tesaglitazar<br>#3  PIK3CB ↔ TGX-221<br>IHH-4<br>#7  MMP2 ↔ Marimastat<br>#8  BMPR1B ↔ DMH-1<br>TPC-1 Pan-toxic compounds<br>No target match ×<br>Predicted hits 10 repeats Predicted hits 10 repeats<br>CellGemma<br>(d)<br>B-CPAP IHH-4 TPC-1<br>Vehicle R1<br>Vehicle R2<br>NVP-BHG712 R1<br>NVP-BHG712 R2<br>Marimastat R1<br>Marimastat R2<br>DMH-1 R1<br>DMH-1 R2<br>(e) GPNMB<br>300 B-CPAP IHH-4 TPC-1<br>200<br>100<br>0<br>Vehicle Vehicle Vehicle<br>NVP-BHG712 Marimastat DMH-1 NVP-BHG712 Marimastat DMH-1 NVP-BHG712 Marimastat DMH-1<br>Concentration (μM)<br>0.31 0.63 1.25 2.5 5 20 50 1 5 10 20 0.31 0.63 1.25 2.5 5 20 50 1 5 10 20 0.31 0.63 1.25 2.5 5 20 50 1 5 10 20<br>Toxicity & safety<br>Viability & druggability<br>Intensity (A.U.)<br>GPNMB Median Fluorescence<br><!-- End of picture text -->

**Figure 5** _|_ **Virtual genetic and pharmacological screens nominate GPNMB surface modulators in thyroid carcinoma. (a)** Schematic illustrating the proposed rationale to use CellGemma-guided perturbations to increase cell-surface GPNMB expression and enhance susceptibility to GPNMB CAR T cell killing. **(b)** Baseline cell-surface GPNMB expression in FTC-133 (GPNMB<sup>Positive</sup> ), B-CPAP (GPNMB<sup>Low</sup> ), IHH-4 (GPNMB<sup>Negative</sup> ), and TPC-1 (GPNMB<sup>Negative</sup> ) thyroid carcinoma cell lines, assessed by non-permeabilized flow cytometry using the CR011 anti-GPNMB antibody compared to secondary-only controls. Two replicates are shown per condition. **(c)** Integrated virtual genome-wide knockdown (19,880 genes) and small-molecule (15,000 compounds) screens across B-CPAP, IHH-4, and TPC-1 cells, with ten prediction repeats per perturbation. Target–drug concordance, together with viability, druggability, and toxicity considerations, prioritized candidate interventions predicted to increase GPNMB expression. **(d)** Representative flow cytometry of cell-surface GPNMB following 48 h treatment with NVP-BHG712 (2 _._ 5 _𝜇_ M), marimastat (20 _𝜇_ M), or DMH-1 (10 _𝜇_ M) in B-CPAP, IHH-4, and TPC-1 cells. Vehicle-treated controls are shown in gray. Two replicates are shown per condition. **(e)** Concentration-dependent changes in cell-surface GPNMB expression following 48 h treatment with NVP-BHG712 (0 _._ 31–5 _𝜇_ M), DMH-1 (1–20 _𝜇_ M), or marimastat (20–50 _𝜇_ M) across B-CPAP, IHH-4, and TPC-1 cells. Bars show GPNMB median fluorescence intensity (MFI) across two replicates (open circles). 

12 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

negative thyroid cancer cell lines, simulating individual knockdown of 19,880 protein-coding genes and responses to 15,000 small-molecule compounds (Figure 5c). Across simulation repeats, these screens generated more than one million predicted perturbation profiles across the thyroid panel, a scale of combinatorial genetic and chemical screening that would be experimentally intractable. 

To distill these predictions into high-confidence candidates for wet-lab validation, we filtered both screens for replicate consistency ( _𝑍_ -score) and positive predicted GPNMB log-fold change (LFC _>_ 0) across the simulation repeats, and combined the results of both screens to identify small molecules whose predicted GPNMB upregulation directionally agreed with knockdown of their annotated target genes. We then removed cytotoxic molecules using DepMap PRISM/GDSC viability data, excluded essential target genes using DepMap CRISPR dependency scores, verified baseline target expression, and ranked the remaining compounds by a target–drug concordance score across the three thyroid lines (Figure 5c; Section M.4.1; Supplementary Table A.21). Evaluating the genetic and drug screens together nominated NVP-BHG712 (annotated target EPHA2, concordance rank #1) alongside compounds paired with distinct annotated targets: tesaglitazar (PPARA, #2), TGX-221 (PIK3CB, #3), marimastat (MMP2, #7), and the BMP type I receptor inhibitor DMH-1 (annotated across ALK1/ACVRL1, ALK2/ACVR1, ALK3/BMPR1A, and ALK6/BMPR1B; matched via BMPR1B, #8), five compounds that we selected from the top ten concordance leads for experimental testing based on annotated target diversity, compound availability, and pathways of interest to the investigators. These combined virtual screens enabled us to quickly prioritize potential modulators of GPNMB to test in the lab. 

**Evaluating candidate molecules for GPNMB induction across diverse thyroid lines** From this prioritized list, we selected compounds to test their ability to increase GPNMB expression in the thyroid panel. Given that GPNMB is a protein with lysosomal as well as cell-surface localization [55], a predicted transcriptional increase would not necessarily result in increased surfacelocalized GPNMB. We thus conducted non-permeabilized flow cytometry after 48 hours of treatment to measure the effect of these drugs on surface-accessible GPNMB directly. Treatment with NVPBHG712, marimastat, and DMH-1 increased surface GPNMB to differing extents in B-CPAP cells (Figure 5d; Supplementary Figure A.12). NVP-BHG712 also increased surface GPNMB in IHH-4 and TPC-1 cells, whereas marimastat and DMH-1 showed minimal effects. Neither tesaglitazar nor TGX-221 had a discernible effect across the three thyroid carcinoma cell lines under the conditions tested (Supplementary Figure A.12). 

We next evaluated concentration–response relationships across a range of concentrations (Table M.5) for the three active compounds. NVP-BHG712 induced concentration-dependent increases in surface GPNMB across all three cell lines, whereas concentration-dependent responses to marimastat and DMH-1 were restricted to B-CPAP (Figure 5e; Supplementary Figures A.13 to A.15). Together, these results demonstrate the predictive value of CellGemma-prioritized compounds to increase the surface abundance of a therapeutically relevant tumor antigen, though this activity depends on the compound and cellular context. 

**Pharmacological modulation enhances GPNMB CAR T cell activity in select thyroid carcinoma models** To assess whether pharmacological modulation of surface GPNMB translated into enhanced GPNMB CAR T cell activity, we pretreated thyroid carcinoma cells with selected compounds and evaluated their susceptibility to human GPNMB CAR T cells generated from two donors (Figure 6a,b). Matched untransduced T cell controls allowed us to assess the effects of combined drug treatment and GPNMB CAR T cells relative to identically drug-treated tumor cultures containing untransduced T cells from the same human (Figure 6b; Supplementary Figures A.16 to A.18). Consistent with our previous observations, GPNMB CAR T cells showed limited antitumor 

13 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
(a)<br>Thyroid carcinoma cells 48 h drug pretreatment Add T cells Live-cell GFP imaging<br>e.g., NVP-BHG712 → GPNMB↑<br>GPNMB Vehicle UTD T cells GFP⁺ tumor persists<br>Matched control Confluent monolayer<br>NVP-BHG712<br>Drug<br>removal<br>Primed tumor cell Marimastat<br>GPNMB CAR T GFP⁺ tumor cleared<br>DMH-1 CR011 scFv Selective cytolysis<br>B-CPAP · IHH-4 · TPC-1<br>–48 h  Seed & single-drug dose 0 h  Drug removal & T cells 24 h ~49 h  Representative imaging 72 h<br>UTD (dashed / light grey bar) GPNMB CAR (solid / colored bar) Donor 578 Donor 675<br>B-CPAP IHH-4 TPC-1<br>(b) Vehicle NVP-BHG712 Vehicle NVP-BHG712 Vehicle NVP-BHG712<br>125 125 300 500 125 125<br>100 100 400 100 100<br>75 75 200 300 75 75<br>50 50 100 200 50 50<br>25 25 100 25 25<br>0 0 0 0 0 0<br>Marimastat DMH-1 Marimastat DMH-1 Marimastat DMH-1<br>125 125 250 300 125 125<br>100 100 200 100 100<br>75 75 150 200 75 75<br>50 50 100 100 50 50<br>25 25 50 25 25<br>0 0 0 0 0 0<br>0 24 48 72 0 24 48 72 0 24 48 72 0 24 48 72 0 24 48 72 0 24 48 72<br>Time (h) Time (h) Time (h) Time (h) Time (h) Time (h)<br>(c)<br>48.7 h 48.5 h 49.2 h<br>Vehicle NVP-BHG712 Vehicle NVP-BHG712 Vehicle NVP-BHG712<br>(d)<br>125 400 125<br>100 300 100<br>75 75<br>200<br>50 50<br>100<br>25 25<br>0 0 0<br>Vehicle NVP-BHG712 Marimastat DMH-1 Vehicle NVP-BHG712 Marimastat DMH-1 Vehicle NVP-BHG712 Marimastat DMH-1<br>Tumor area (%)<br>Tumor area (%)<br>UTD<br>GPNMB CAR<br>Tumor area (%)<br><!-- End of picture text -->

**Figure 6** _|_ **Pharmacological GPNMB induction enhances GPNMB CAR T cell killing in select thyroid carcinoma models. (a)** Workflow schematic illustrating 48 h single-agent pretreatment of B-CPAP, IHH-4, and TPC-1 cells, drug removal, co-culture with matched untransduced (UTD) control or GPNMB CAR T cells, and real-time GFP<sup>+</sup> imaging. **(b)** Real-time co-culture trajectories (0–72 h normalized tumor area, %; mean _±_ s.d. across human Donors 578 and 675) in cells pretreated for 48 h with vehicle, NVP-BHG712 (2 _._ 5 _𝜇_ M), marimastat (20 _𝜇_ M), or DMH-1 (10 _𝜇_ M) and co-cultured with GPNMB CAR T cells at 2 _×_ 10<sup>4</sup> viable CAR-positive cells per well (solid lines) or matched UTD controls (dashed lines; vertical dotted line marks _∼_ 49 h representative imaging). **(c)** Representative GFP fluorescence microscopy (2 _×_ 2 per line: ND578 UTD [top] _vs._ GPNMB CAR [bottom]; vehicle [left] _vs._ NVP-BHG712 [right]) at 48 _._ 7 h in B-CPAP, 48 _._ 5 h in IHH-4, and 49 _._ 2 h in TPC-1. **(d)** Quantification of tumor area _∼_ 49 h following T cell addition. UTD (light gray) and GPNMB CAR (colored) (% of baseline; bars show two-donor mean _±_ s.d., with individual values for Donor 578 [circles] and Donor 675 [squares]). 

14 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

activity against vehicle-treated B-CPAP cells and no detectable activity against vehicle-treated IHH-4 or TPC-1 cells. NVP-BHG712 pretreatment markedly enhanced GPNMB CAR T cell activity against B-CPAP and rendered previously unresponsive IHH-4 cells susceptible to strong antitumor effects. TPC-1, however, showed limited additional benefit despite increased surface GPNMB (Figure 6b–d; Supplementary Figures A.16 to A.18). Marimastat and DMH-1 also enhanced GPNMB CAR T cell activity only against B-CPAP, consistent with their effects on surface GPNMB in this model (Figure 6b,d; Supplementary Figure A.16). 

Together, these proof-of-concept findings support that CellGemma can prioritize perturbations that increase surface antigen expression and, in responsive cellular contexts, enhance CAR T cell killing. Although the selectivity of these effects for tumor cells over healthy tissues remains an open question, these results illustrate the potential of model-guided predictions to generate experimentally testable hypotheses for cancer biology and to inform therapeutic strategies. 

### **4. Discussion** 

While AI has made meaningful advances across biology, the ability to predict how a cell responds to interventions remains a crucial area of weakness. CellGemma provides a unified framework for predicting transcriptional responses across small-molecule, genetic, cytokine, and clinical perturbations. By combining biological pretraining with perturbation fine-tuning, the model accommodates these settings using a single set of LLM weights. Its residual formulation focuses prediction on context-dependent responses beyond effects captured by population-level averages. The strength of these averages as benchmark baselines underscores the importance of this distinction: predicting a shared response and recovering the variation associated with a particular cellular context are different learning objectives. Across the evaluated settings, CellGemma’s improvement over population-mean baselines supports the utility of explicitly modeling this context-dependent component. 

The data-scaling experiments also suggest implications for the design of perturbation datasets (Section 2.3). Within the training regime examined here, reducing the number of observations per condition had less effect on held-out performance than reducing the diversity of perturbations or cellular contexts. This finding suggests that broader coverage of perturbation–context combinations can provide information that additional sampling of existing conditions does not readily replace. For datasets intended to support generalizable response prediction, expanding condition diversity may therefore be particularly valuable once individual conditions are sufficiently characterized. The balance between coverage and sampling depth will require evaluation in settings with different response magnitudes, measurement quality, and cellular heterogeneity. 

A critical consideration is not only how to train these models, but how to use them to enable biological discovery. Here we have described a prospective proof of concept in which model-prioritized compounds increased surface GPNMB and enhanced GPNMB CAR T cell activity in select thyroid carcinoma models (Section 3). Given the speed and low costs of virtual screens, we conducted multiple simulations and complementary genetic and pharmacologic screens to assess prediction consistency and prioritize candidates before moving into the wet lab for validation. This illustrates a potential role for AI in scientific decision-making, in which model-supported predictions across different intervention types help inform which experiments to pursue. Agreement across these predictions supported candidate selection, although shared model assumptions could produce consistent errors across both screens. Experimental testing therefore remained essential to establish biological activity. 

Pharmacological modulation of GPNMB expression has previously been explored as a strategy to enhance targeted therapy. In melanoma, BRAF and MEK inhibition increased GPNMB expression through a partly MITF-dependent transcriptional response, and combination treatment with the 

15 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

GPNMB-targeted antibody–drug conjugate glembatumumab vedotin improved tumor control in preclinical models [45]. Our experiments extend this concept to model-guided nomination of compounds that increase surface GPNMB and their evaluation with GPNMB CAR T cells in thyroid carcinoma models. The compounds identified here have different annotated target profiles, raising questions about additional routes to regulating surface GPNMB abundance. For NVP-BHG712, the contribution of EPHA2 relative to other kinase targets remains to be established [61]. Marimastat could increase surface GPNMB through reduced proteolytic shedding, given the established role of ADAM10 in GPNMB ectodomain release [46]. DMH-1’s inhibition of BMP–SMAD signaling provides another candidate pathway for investigating GPNMB regulation [19]. Whether these interventions act through distinct mechanisms or converge on shared downstream regulators is an important consideration of future work. 

Further work is needed to establish how these interventions affect antigen expression in healthy tissues and whether dosing and treatment schedules can achieve tumor sensitization while maintaining a therapeutic window. This is particularly important for tumor-associated antigens that are also expressed by healthy cells, where increased antigen expression could increase susceptibility to ontarget, off-tumor toxicity. The pulmonary toxicity reported with highly active mesothelin-directed CAR T cells illustrates the clinical consequences of target expression in healthy tissues [17]. We focused on increasing expression of a tumor-associated antigen in tumor cells with low baseline expression, but a related application would be to identify perturbations that reduce tumor-associated antigen expression in healthy tissues. Whether such differential regulation can be achieved and used to widen the therapeutic window remains a promising direction. 

Several limitations define the scope of these conclusions. The population priors used by CellGemma depend on training coverage, and predictions for unseen perturbations and contexts may rely on less informative priors (Section M.1.1). The truncated residual representation also limits continuous ranking across genes outside the generated sequence, contributing to trade-offs on threshold-free evaluation metrics (Section 2.2). Moreover, training data are concentrated in cancer cell lines and immune cells, leaving broader tissue and disease generalization insufficiently characterized. The prospective experiments were conducted in established tumor cell lines, leaving activity in more complex tumor and immune environments to be established. 

### **5. Conclusion** 

We have presented CellGemma, an autoregressive language model that predicts transcriptional responses to small-molecule, genetic, cytokine, and clinical perturbations. The model is conditioned on the population-level response and generates the context-specific residual, so that capacity is allocated to the component of the response that summary-statistic baselines cannot recover. Across 32 held-out settings spanning 10 datasets, 235 cell lines, and 20 tissues, a single set of LLM weights exceeded the mean-shift baseline on Pearson Δ in every setting, including zero-shot regimes with no perturbation-specific or cell-line-specific prior. Data-scaling experiments showed that performance is governed by the number of distinct perturbation and context combinations rather than by observations per condition. In a prospective validation study, interventions selected from ranked model output were confirmed experimentally: small-molecule modulators prioritized by target–drug concordance across virtual genetic and chemical screens (NVP-BHG712, marimastat, and DMH-1) increased surface GPNMB expression and enhanced GPNMB CAR T cell activity in select thyroid carcinoma models. These results establish that a language model trained on the residual objective generalizes across perturbation classes and yields experimentally validated candidates. 

16 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

#### **_Acknowledgments_** 

This project was a collaboration between teams at Google DeepMind, Google Research, and the University of Pennsylvania. We thank Taedong Yun, Souradeep Basu, Adam Gayoso, Žiga Avsec, and Elisa Wong for their valuable feedback. We thank Radu Lazar, James Walker, Roz Onions, Rob Brisk, Valentin Liévin, Tao Tu, Sarah Fitzgerald, Sahar Abdulrahman, Mavish Mahomed-Silva, Rebeca Santamaria-Fernandez, Shanice Onike, Chelsea Kwakye, Scott Crowell, Uchechi Okereke, Rishad Patel, Anand Rao, Andrew Lingao, Abigail Trueblood, Carey Radebaugh, Fred Alcober, Andrew Fuchs, Kevin Kal, S. Sara Mahdavi, Alvin Rajkomar, Catherine Pollard, Abhishek Bapna, Aleksandra Faust, Lizzie Dorfman, Katherine Chou, Michael Howell, Susan Thomas, Ronit Levavi Morad, Yossi Matias, James Manyika, and Koray Kavukcuoglu for technical, cross-functional, legal, governance, and release support. We especially thank the Google DeepMind compute and infrastructure team, including Alex Siegman, Amy Shen, Kris Prabhu, and Michael Huber, for managing the computational resources essential for training and evaluating our models. We thank Annalisa Pawlosky for valuable discussions regarding experimental design. We also thank Luciano Martins, Sherif El Abd, Omar Sanseviero, Maarten Grootendorst, Sara Smoot, Kat Black, and Olivier Lacombe for their support with the open-weight release, developer tooling, and interactive demos. 

We thank Abhinav Adduri, Hani Goodarzi, Yusuf Roohani, Johnny Yu, and Nima Alidoust for helpful discussions and clarification regarding the STATE model architecture, preprocessing pipelines, and benchmark data, as well as valuable insights into the Tahoe-100M dataset. We thank Hamed Shirzad for helpful discussions on TxPert modeling details. 

We thank Carolyn Shaw, Jian Li, Donna Gonzales, and Yujie Ma for their logistical support. The authors thank Max Eldabbas, Emileigh Maddox, Tanishk Sinha, and Jiayi Shu of the Human Immunology Core (HIC) at the Perelman School of Medicine at the University of Pennsylvania for assistance with isolation of primary human T cells. The HIC is supported in part by NIH P30 AI045008 and P30 CA016520. Daniel J. Baker was supported by the Norman and Selma Kron Endowed Fellowship and the Centurion Foundation Innovation Fund. 

#### **_Data availability_** 

All single-cell and bulk transcriptomic datasets used for pretraining, perturbation fine-tuning, and benchmarking of CellGemma are publicly available from their original sources: **Chemical perturbation screens:** Tahoe-100M [68] is available through the Arc Institute Virtual Cell Atlas; SciPlex 3 [53] is available from the Gene Expression Omnibus (GEO) under accession GSE139944; EmeraldBay [57] is available from Hugging Face; and LINCS L1000 [54] is available via the Broad Institute Connectivity Map portal and GEO under accessions GSE92742 and GSE70138. **Genetic perturbation screens:** The Norman Combinatorial CRISPRa screen [36] is available from GEO under accession GSE133344; the Nadig & Replogle Perturb-seq screens across K562, RPE1, HepG2, and Jurkat cell lines [35, 41] are available via Figshare and GEO under accession GSE264667; and the 2025 Virtual Cell Challenge benchmark [44] is available through the Arc Institute Virtual Cell Atlas. **Immune stimulation and clinical cohorts:** The Parse 10M PBMC cytokine screen [37] is available through Parse Biosciences; the Dong PBMC cytokine screen [15] is available from Dryad; and the 20 clinical immunotherapy scRNA-seq datasets in TISCH2 Cohorts [18] are available through the Tumor Immune Single-cell Hub under GEO accessions GSE111014, GSE115978, GSE117156, GSE117988, GSE120575, GSE123813, GSE125881, GSE136394, GSE141383, GSE143317, GSE147082, GSE147989, GSE152469, GSE153697, GSE159251, GSE161801, GSE164551, GSE166181, and GSE176021. **Pretraining corpora and reference databases:** Single-cell pretraining corpora were obtained from CZ CELLxGENE Discover and the Human Cell Atlas [38, 40, 42], as well as 

17 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

scBaseCount [66]. Literature-derived functional gene summaries were sourced from WikiCrow [51]. 

#### **_Code availability_** 

The inference code, trained CellGemma model weights, extended gene-native tokenizer (comprising the 262,144 base Gemma 4 vocabulary tokens and 19,881 canonical HGNC human protein-coding gene tokens), and pretrained expression reconstruction decoders (expression decoder weights and configuration files) will be publicly released under the Apache 2.0 License on Hugging Face at `https://huggingface.co/google/cellgemma-e4b` . 

#### **_Inclusion and ethics_** 

While foundation models offer substantial promise for biological discovery, responsible development requires attention to dataset representation, interpretability, and translational boundaries. Current public transcriptomic atlases remain disproportionately concentrated in immortalized cancer cell lines and specific populations, underscoring the ongoing need for broader tissue, ancestry, and disease representation to avoid propagating biological biases. CellGemma is a research-stage model intended to generate experimentally testable hypotheses rather than direct clinical recommendations, and while predicting explicit gene-level shifts provides biological grounding, mechanistic interpretability of large sequence models remains an active area of study. All computational training and evaluation datasets were obtained from publicly accessible, de-identified repositories in accordance with their data-use terms, and all experiments using de-identified primary human donor T cells complied with institutional ethical regulations. 

#### **_Author Contributions_** 

E.W., P.M., and S.A. conceived the CellGemma framework, designed the study, and led the development, evaluation, and manuscript preparation. E.W., P.M., L.F., M.G., S.AL., B.P., and S.A. conceptualized and developed the residual perturbation modeling formulation, gene-native tokenization, biological knowledge-graph serialization, neural expression reconstruction architecture, and training methodologies. E.W. and P.M. designed and executed the single-cell and bulk transcriptomic data curation, variance-preserving micro-pseudobulking, and optimal transport control-pairing pipelines. E.W., P.M., L.F., and S.AL. designed the generalization holdout splits, implemented the competing benchmark baselines, and conducted the quantitative evaluations. E.W., P.M., M.G., G.C., and A.H. developed the underlying training software, inference pipelines, and scalable compute infrastructure. For the prospective GPNMB and CAR T validation, W.Z., D.Z., and D.J.B. developed the concept of manipulating surface antigens _in silico_ and pharmacologically for CAR T cell therapy, established the solid-tumor cancer models and GPNMB-targeted CAR T constructs, and designed and led the experimental validation assays, with _in silico_ virtual knockdown and compound screening led by E.W., P.M., and S.A. D.S. and J.C. provided clinical and experimental design guidance for the translational validation study. K.K. managed cross-functional operations, external research agreements, and governance approvals. D.H., J.B., R.H., P.K., V.M., Z.G., C.H.J., Z.A., and B.P. provided strategic guidance and institutional support. E.W., P.M., L.F., M.G., S.AL., and S.A. wrote the initial draft of the manuscript, with input from W.Z., D.Z., J.M.G., A.S., S.I.K., C.H.J., Z.A., and D.J.B. on the experimental validation section. D.J.B. and S.A. jointly supervised this work: D.J.B. directed the GPNMB and CAR T immunotherapy design and validation, and S.A. directed the overall CellGemma research program. All authors critically reviewed and revised the manuscript and approved the final version. 

18 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

#### **_Competing interests_** 

This study was funded in part by Alphabet Inc. and/or a subsidiary thereof (“Alphabet”). E.W., P.M., S.AL., M.G., G.C., A.H., D.S., J.C., K.K., V.M., Z.G., B.P., P.K., D.H., R.H., J.B., and S.A. are employees of Alphabet and may own stock as part of the standard compensation package. S.AL. and L.F. contributed to this work during a Student Researcher appointment at Google. D.J.B. has received research funding from Google for work that is not related to this publication. C.H.J. is a scientific cofounder in Dispatch Biotherapeutics, Bluewhale Bio, Marble Therapeutics and is a scientific adviser to BluesphereBio, Cabaletta, Cartography, Cellares, Cellcarta, Celldex, Danaher, Decheng, Kite, Moonlight Bio, Persistence Therapeutics, Qihan Bio, Shinobi, T.Rx Capital, Verismo, Vittoria Bio and WIRB-Copernicus group. C.H.J. is an inventor on patents or patent applications licensed to the Novartis Institutes of Biomedical Research and Kite Pharma, and may receive license revenue from such licenses. C.H.J. and the University of Pennsylvania have patents pending or issued related to the use of gene modification in T cells for adoptive T cell therapy. W.Z., D.Z., J.M.G., A.S., S.I.K., and Z.A. declare no competing interests. 

19 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

## **METHODS** 

### **M.1. Model** 

#### **M.1.1. Cell Sequence Representation & Prompt Design** 

To enable autoregressive language models to predict perturbation responses, we formulate transcriptomic changes as structured language modeling sequences (Figure M.1). This methodology maps continuous expression profiles into discrete, rank-ordered gene token sequences within a conversational prompting schema. 

**Cell Sentences.** To represent the initial unperturbed cellular state, we construct rank-ordered cell sentences. For a normalized baseline control profile **x** ctrl _∈_ R<sup>_𝐺_</sup> , expressed genes ( _𝑥_ ctrl _,𝑔 >_ 0) are sorted in descending order of expression magnitude. The top- _𝐾_ source expressed genes ( _𝐾_ source = 1 _,_ 000) are concatenated into a space-separated sequence of dedicated gene tokens: 



<!-- Start of picture text -->
s ctrl =  𝑔 (1) 𝑔 (2) . . . 𝑔 ( 𝐾 source) (M.1)<br><!-- End of picture text -->

where _𝑥_ ctrl _,𝑔_ (1) _≥ 𝑥_ ctrl _,𝑔_ (2) _≥· · · ≥ 𝑥_ ctrl _,𝑔_ ( _𝐾_ source) _>_ 0. This rank-based formulation captures the cell’s baseline transcriptional identity while remaining invariant to absolute sequencing depth. 

**Gene-Native Tokenization.** Standard language model tokenizers rely on Byte-Pair Encoding [49] or SentencePiece [27] algorithms that fragment canonical gene symbols into arbitrary sub-words ( _e.g._ , the standard Gemma 4 tokenizer decomposes `CD274` into tokens `CD` , `2` , `7` , `4` ), disrupting whole gene identities and inflating sequence length. To preserve biological semantics, CellGemma extends the foundational tokenizer vocabulary of 262,144 tokens with 19,881 dedicated gene tokens corresponding to canonical protein-coding genes. 

While standard tokenizers encode a gene using 3 _−_ 4 tokens, the dedicated gene vocabulary maps each gene to a single learnable token ( _e.g._ , `CD274` is a single token) and therefore significantly reduces the context length required to encode longer cell sentences (Figure A.3). Consequently, it enables modeling much longer sequences which would otherwise have to be truncated to fit into the context length limit of the backbone LLM. New learnable gene tokens are initialized randomly following the same normalization strategy as original Gemma 4 tokens. 

**Textual Interactome Representation for Genetic and Cytokine Perturbations.** While small-molecule perturbations possess rich textual representations via chemical SMILES strings, genetic perturbations (CRISPR activation and interference, CRISPRa/i) and cytokine stimulations are typically denoted only by isolated gene symbols. When predicting responses to novel or unseen perturbations, standalone gene identifiers lack the structural and mechanistic context required for zero-shot generalization. To provide CellGemma with a generalizable textual representation of gene-defined perturbations, we convert known PPIs from the STRING database [58] into natural language relational sentences. By explicitly conditioning the model on the target gene’s functional neighborhood, CellGemma can reason over shared pathway architectures and signaling cascades to infer perturbation effects on unobserved targets. 

STRING aggregates functional associations across direct biophysical assays, curated pathway knowledge bases, co-expression modules, and biomedical literature, assigning each interaction an evidence confidence score from 0 to 1. We map all interactome protein identifiers to canonical Hugo Gene Nomenclature Committee (HGNC) gene symbols matching our 19,881 protein-coding vocabulary, resolving aliases and readthrough transcripts. For each perturbed gene or cytokine ligand, we 

20 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

extract its local network by retrieving its top _𝐾_ = 20 strongest interacting partners. We prioritize high-confidence connections (score _≥_ 0 _._ 700, requiring at least three partners) and fall back to medium-confidence interactions ( _≥_ 0 _._ 400) for less-studied genes so every target retains network context. We then serialize this local graph into relational triples (for example, `BCL2L11 functional MCL1` ). The serialized text first lists direct connections between the target and its 20 partners, followed by interactions among the partners themselves. We enforce a 500-word budget so the resulting interactome sentences fit compactly into the prompt alongside the control cell sentence (Table M.3; Section A.3.2). 

**Residual Response Sequences.** We formulate perturbation response modeling as predicting residual transcriptional shifts relative to empirical baseline priors. For an unperturbed baseline control profile **x** ctrl _∈_ R<sup>_𝐺_</sup> and its paired post-perturbation profile **y** pert _∈_ R<sup>_𝐺_</sup> , we decompose the observed state as: 



<!-- Start of picture text -->
y pert = max( 0 ,  x ctrl + Δ ¯ ) +  𝛿 res (M.2)<br><!-- End of picture text -->

where **Δ**<sup>¯</sup> _∈_ R<sup>_𝐺_</sup> is an empirical reference shift and **_𝛿_** res _∈_ R<sup>_𝐺_</sup> represents the cell-specific residual response. Equivalently, defining the reference baseline state as **x** base = max( **0** _,_ **x** ctrl + **Δ**<sup>¯</sup> ), the target residual vector is **_𝛿_** res = **y** pert _−_ **x** base. Rather than predicting the full post-perturbation profile **y** pert from scratch, CellGemma specifically learns to predict this residual shift **_𝛿_** res, directly modeling the cell-specific residual that deviates from the reference baseline (Section A.3.2). 

While perturbation shifts can be predicted directly from unperturbed control cells ( **Δ**<sup>¯</sup> = **0** , where **x** base = **x** ctrl), conditioning on population-level empirical priors provides strong biological anchors that direct generative modeling capacity toward cell-specific variation. To formalize these priors, let _𝑐_ index a biological background context (such as a specific cancer cell line, biological donor, or cell type). We define the context-specific control mean **x** ¯ _𝑐_ and perturbed mean **y** ¯ _𝑐,𝑝_ over training cells as: 



<!-- Start of picture text -->
1 1<br>x ¯ 𝑐 = ∑︁ x ( 𝑖 ) , y ¯ 𝑐,𝑝 = ∑︁ y ( 𝑖 ) (M.3)<br>|𝒞𝑐| 𝑖∈𝒞𝑐 |𝒫𝑐,𝑝| 𝑖∈𝒫𝑐,𝑝<br><!-- End of picture text -->

where _𝒞𝑐_ is the set of unperturbed control cells in context _𝑐_ , and _𝒫𝑐,𝑝_ is the set of cells in context _𝑐_ treated with perturbation _𝑝_ . We define empirical baseline priors **Δ**<sup>¯</sup> : 

- **Perturbation-Specific Shift (Δ**<sup>¯</sup> **pert** _,𝑝_ **):** The average transcriptional shift for perturbation _𝑝_ aggregated across all biological background contexts where perturbation _𝑝_ was observed ( _𝒜𝑝_ = _{𝑐_ : _|𝒫𝑐,𝑝| >_ 0 _}_ ): 



<!-- Start of picture text -->
1<br>Δ ¯ pert ,𝑝 = ∑︁ (︀ y ¯ 𝑐,𝑝 − x ¯ 𝑐 )︀ (M.4)<br>|𝒜𝑝|<br>𝑐∈𝒜𝑝<br><!-- End of picture text -->

Averaging across background contexts (cell lines, or independent donors and cell types in multi-donor screens) extracts the shared, context-invariant perturbation signature. Here, the residual **_𝛿_** res captures cell-line-, donor-, and cell-specific deviations beyond the stereotyped perturbation response. 

- **Cell-Line-Specific Shift (Δ**<sup>¯</sup> **cell** _,𝑐_ **):** The average response shift of a given cellular background context _𝑐_ across all perturbations observed in that context ( _ℬ𝑐_ = _{𝑝_ : _|𝒫𝑐,𝑝| >_ 0 _}_ ): 



<!-- Start of picture text -->
1<br>Δ ¯ cell ,𝑐 = ∑︁ (︀ y ¯ 𝑐,𝑝 − x ¯ 𝑐 )︀ (M.5)<br>|ℬ𝑐|<br>𝑝∈ℬ𝑐<br><!-- End of picture text -->

Here, the residual **_𝛿_** res isolates perturbation-specific effects beyond the general cellular background shift. 

21 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

- **Global Shift (Δ**<sup>¯</sup> **global):** The dataset-wide average transcriptional shift across all observed condition pairs: 



<!-- Start of picture text -->
1<br>Δ ¯ global = ∑︁ ∑︁ (︀ y ¯ 𝑐,𝑝 − x ¯ 𝑐 )︀ (M.6)<br>∑ 𝑝 |𝒜𝑝| 𝑝 𝑐∈𝒜𝑝<br><!-- End of picture text -->

providing a uniform reference anchor across the entire screen. 

- **Combinatorial Additive Shift (Δ**<sup>¯</sup> **additive):** For combinatorial multi-target interventions (such as pairwise CRISPR activations in Norman Combinatorial CRISPRa), when constituent perturbations _𝑝_ 1 and _𝑝_ 2 are observed individually during training, their single-perturbation shifts are combined into a linear additive reference prior: 



<!-- Start of picture text -->
Δ ¯ additive = Δ ¯ pert ,𝑝 1 + Δ ¯ pert ,𝑝 2 (M.7)<br><!-- End of picture text -->

Here, the residual **_𝛿_** res captures non-linear synergistic or epistatic interactions beyond additivity. 

To provide this empirical anchor to the language model, the reference baseline state **x** base = max( **0** _,_ **x** ctrl + **Δ**<sup>¯</sup> ) is serialized into a rank-ordered Cell Sentence following Equation (M.1) and injected into the user prompt under the corresponding conditioning field ( _e.g._ , `Mean Cell Line prediction:` , Table M.3). CellGemma is then conditioned to generate the signed residual response sequence **s** res that models cell-specific deviations from this prior. 

To serialize the continuous residual vector **_𝛿_** res into a language modeling sequence, expressed genes are ranked by absolute residual magnitude _|𝛿_ res _,𝑔|_ . Genes with positive residual shifts ( _𝛿_ res _,𝑔 >_ 0) receive a + prefix ( _e.g._ , `+CD274` ), while downregulated residuals ( _𝛿_ res _,𝑔 <_ 0) receive a _−_ prefix ( _e.g._ , `-MYC` ). Interleaving the top ranked upregulated and downregulated genes yields a signed, alternating **Residual Response Sequence** of variable length determined by the number of responsive differential shifts: 



<!-- Start of picture text -->
s res = + 𝑔 + − 𝑔 − +  𝑔 + − 𝑔 − . . . +  𝑔 + − 𝑔 − (M.8)<br>(1) (1) (2) (2) ( 𝐾 target) ( 𝐾 target)<br><!-- End of picture text -->

which CellGemma learns to generate autoregressively. When _𝑁_ up _̸_ = _𝑁_ down, once the minority direction is exhausted, the remaining genes from the predominant direction are appended consecutively as unipolar signed tokens. 

**Multi-Task Residual Training and Split-Dependent Inference.** During model training, CellGemma is exposed to multiple residual response formulations within a unified multi-task training mixture. For each training sample, prompts are generated under varying baseline prior conditionings: perturbation-specific shift ( **Δ**<sup>¯</sup> pert _,𝑝_ ), cell-line-specific shift ( **Δ**<sup>¯</sup> cell _,𝑐_ ), and global shift ( **Δ**<sup>¯</sup> global), alongside linear additive combinations ( **Δ**<sup>¯</sup> additive) for multi-target screens. Exposing the model to this spectrum of baseline priors prevents reliance on any single reference vector and trains CellGemma to resolve residuals across diverse baseline information regimes. 

During inference, the baseline shift injected into the prompt is determined by the holdout benchmark split (Section M.2.3): 

- **Unseen Contextual Combinations:** Because perturbation _𝑝_ was observed during training in alternative cellular contexts, the cross-context perturbation-specific shift **Δ**<sup>¯</sup> pert _,𝑝_ is computed across training observations and injected into the prompt, tasking CellGemma with predicting cell-line-specific residual adaptations beyond the shared perturbation effect. 

- **Unseen Perturbations and Unseen MoAs:** For novel interventions where perturbation _𝑝_ is withheld from training, **Δ**<sup>¯</sup> pert _,𝑝_ cannot be computed. In this zero-shot intervention setting, the prompt conditions on the cell-line-specific shift **Δ**<sup>¯</sup> cell _,𝑐_ (capturing background cellular responsiveness), the global shift **Δ**<sup>¯</sup> global, or unconditioned control prediction ( **Δ**<sup>¯</sup> = **0** ). 

22 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

- **Unseen Cell Lines and Lineages:** When predicting on an unobserved cellular background _𝑐_ , context-specific shifts **Δ**<sup>¯</sup> cell _,𝑐_ are unavailable. CellGemma is conditioned on **Δ**<sup>¯</sup> pert _,𝑝_ if the perturbation was characterized in other cell lines, or falls back to **Δ**<sup>¯</sup> global and unconditioned control prediction. 

- **Combinatorial Multi-Target Perturbations:** When individual constituent perturbations were observed during training, the prompt conditions on the linear additive baseline ( **Δ**<sup>¯</sup> additive, Equation (M.7)), tasking CellGemma with predicting epistatic interactions beyond additivity. 

**Prompt Structure and Conditioning Schema.** We format each prediction instance as a multiturn conversation between a `User` conditioning prompt and an `Assistant` target response (Tables M.1 to M.3). These prompts are divided into several components: 

- **Task Instruction:** A natural language directive, sampled from a curated instruction pool, defining the modeling objective and specifying the type of baseline shift. 

- **Biological Metadata:** Contextual annotations describing the intervention and cellular background. For small molecules, this block specifies compound chemical name, canonical SMILES string, experimental concentration, and mechanism descriptions (Table M.1). For genetic perturbations, it supplies target gene symbols, functional summaries, and serialized PPI triples derived from STRING (Table M.3). 

- **Reference Expression:** The unperturbed baseline control cell sentence ( **Source: s** ctrl), optionally accompanied by a pre-computed baseline shift sequence ( **Δ**<sup>¯</sup> ) reflecting the evaluation regime (Table M.2), followed by a final generation prefix ( **Target:** ). 

- **Target Output:** Generated autoregressively by the `Assistant` . For perturbation response, this is the signed alternating residual sequence ( **Residual Response: s** res, Equation (M.8)). 

**Stochastic Metadata Dropout.** To prevent models from developing spurious correlations or relying excessively on specific prompt fields, we employ a two-tiered stochastic metadata dropout protocol during training. Individual metadata fields (compound name, mechanism description, cell line, disease context) are independently dropped with probability _𝑝_ = 0 _._ 5, while all auxiliary metadata fields are simultaneously masked out with an independent probability _𝑝_ = 0 _._ 5. 

#### **M.1.2. Architecture & Training** 

**Base Foundation Model Architecture.** CellGemma is built on Gemma 4 E4B (4.5B effective parameters, 8B total including per-layer embeddings), a dense model from the Gemma 4 family of open autoregressive language models [59]. The decoder-only Transformer backbone interleaves local sliding-window and global self-attention layers in a 5:1 ratio, encodes position with Rotary Position Embeddings (RoPE) on local layers and proportional RoPE (p-RoPE) on global layers, and applies Root Mean Square Normalization (RMSNorm) pre- and post-normalization together with query-key normalization (QKNorm). 

**Two-Stage Training Workflow.** Training proceeds in two sequential stages: 

1. **Pretraining** , which trains input embeddings and output projections for newly registered gene tokens alongside the Transformer backbone on baseline single-cell corpora (CZ CELLxGENE & HCA, scBaseCount) and a biological knowledge base (WikiCrow; Section M.2.1); 

2. **Supervised Fine-Tuning (SFT)** , which fine-tunes backbones on our curated perturbation datasets (Section M.2.2) via autoregressive next-token prediction over conversational sequences ( **x** prompt _,_ **y** target), minimizing the negative log-likelihood loss over target tokens while masking input tokens. 

23 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
(a) Residual Perturbation Modeling (b) Two-Stage Training Curriculum<br>Final Prediction = Mean-Shift Baseline + CellGemma Residual 1. Continued Pre-Training (CPT)    •   445M Cell Sentences  •  +19,881 Gene Tokens<br>Residual GAPDH MT-CO1 ACTB FTH1 RPL13 …<br>Gemma 4 E4B Backbone  +  Gene-Native Tokenizer<br>Mean-shift 1 gene = 1 dedicated token  •  up to 5× token compression  •  10 biology tasks<br>Unperturbed Control Ground TruthPerturbed CellGemmaPrediction CZ CELLxGENE & HCA (45%) scBaseCount (45%) WikiCrow (10%)<br>Perturbation-specific Shared Unchanged<br>+G1 -G2active genes+G3 -G4 +G5 pathway genes-G6 +G7 0 genes 0 2. Residual Perturbation SFT    •   118M Profiles  •  15K+ Interventions  •  235 Cell Lines<br>Source Cell + Mean Prior (μ) + Perturbation Residual DEGs<br>Large Residual Small Residual Zero Residual +CDKN1A -MYC +GDF15 -CCND1 +TP53I3 …<br>Tahoe-100M SciPlex L1000 Replogle Parse …<br>Mean-Shift Baseline Final Prediction (+ / −)<br>(c) Inference & Expression Reconstruction<br>Perturbation Expressed GenesRank Top 1,000 Stage 1 · CellGemma Residual DEGsRanked  Stage 2 · Expression Decoder Predicted Log-FoldChange<br>F HN N Source Mean Shift +HSP90AA1 Rank & Sign Features<br>O MALAT1 MALAT1 Gene-NativeTokenizer -FNDC3B (+ Baseline Reference)<br>(+19,881 genes)<br>SMILES EEF1A1 ACTB +ARL6IP1 Dataset-Specific Baseline +Residual<br>MLP<br>ACTB RPL13 Fine-Tuned -NDRG1<br>Control Cell (Source) Gemma 4 E4B Predicted Single Cell<br>⋮ ⋮ Backbone +TOP2A Non-Negative<br>Soft-Clamp<br>Gene1000 Gene1000 -MDM2<br>Mean-Shift Baseline Predicted Residual Shifts:<br>Autoregressively predicts +0.38 -0.46 +0.30<br>+ Perturbation & Context signed residual DEGs Pathway enrichmentOptional exit: Continuous expressionprofile<br>Mean-Shift Baseline Skip Connection<br><!-- End of picture text -->

**Figure M.1** _|_ **Overview of the CellGemma modeling framework, training curriculum, and inference pipeline. (a) Residual perturbation modeling.** Rather than predicting a full post-perturbation transcriptome directly, CellGemma predicts the residual shift relative to an empirical mean-shift baseline. This focuses modeling capacity on context- and perturbation-specific genes that differ from shared population-level trends, while shared pathway genes carry smaller residuals and unchanged genes remain at zero. **(b) Twostage training curriculum.** Built on a Gemma 4 backbone extended with a gene-native tokenizer (19,881 dedicated single-gene tokens for up to fivefold sequence compression), CellGemma is trained in two sequential stages: continued pre-training (CPT) on 445 million cell sentences spanning CZ CELLxGENE and the Human Cell Atlas (45%), scBaseCount (45%), and WikiCrow gene summaries (10%) across 10 biological tasks, followed by supervised fine-tuning (SFT) on 118 million profiles covering more than 15,000 interventions across 235 cell lines. **(c) Inference and expression reconstruction.** At inference time, the top 1,000 expressed genes of the unperturbed control cell and its mean-shift baseline are paired with the perturbation description (such as a chemical SMILES string) and cellular context. First, CellGemma autoregressively generates a ranked list of signed residual DEGs, which can be used directly for downstream analyses such as pathway enrichment. Second, a lightweight dataset-specific decoder translates the ranked residual genes and baseline reference into continuous residual shifts, which are combined with the mean-shift baseline to produce predicted log-fold changes and perturbed expressions. 

24 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table M.1** _|_ **Structured prompt and target response schema in CellGemma.** An illustrative example of a chemical perturbation response prediction prompt under the perturbation-specific mean baseline setting ( **Δ**<sup>¯</sup> pert), featuring natural language task instruction, chemical and cellular metadata conditioning, unperturbed baseline cell sentence ( **Source:** ), empirical perturbation baseline prior ( **Mean Perturbation prediction:** ), and the signed alternating residual response sequence target response ( **Target:** ). Conditioning variants across all baseline shift formulations for this exact sample are compared in Table M.2. 

##### **User Prompt** 

Infer the transcriptional shifts in the single-cell sample, using ‘Source:’ as a reference, upon treatment with the given perturbation under the defined conditions. You are given the mean perturbation prediction in ‘Mean Perturbation prediction:’ and you need to predict the residual. 

**Drug name:** Infigratinib **Drug SMILES:** CCN1CCN(c2ccc(Nc3cc(N(C)C(=O)Nc4c(Cl)c(OC)cc(OC)c4Cl)ncn3)cc2)CC1 **Concentration:** 0.05 _𝜇_ M **Drug description:** BGJ-398 is a member of the class of phenylureas... It is a potent and selective fibroblast growth factor receptor inhibitor. **Cell name:** CVCL_0399 

**Cell line description:** LoVo (CVCL_0399): A human colorectal adenocarcinoma cell line derived from a metastatic colon cancer... 

**Source:** MT-ND4 MT-ND5 MYO1E MT-ATP6 MT-CO1 PABPC1 EPS8 PDE4D RPS6 PPP3CA ... **Mean Perturbation prediction:** MYO1E PABPC1 MT-ND4 MT-ND5 EPS8 PDE4D MT-ATP6 HSPD1 MT-CO1 NCL ... **Target:** 

##### **CellGemma Response** 

+RPS6 -SLC7A11 +RPS12 -NFIB +RPLP2 -GMDS +RPS8 -PTPRK +RPS19 -RAP1B ... 

**Dataset Mixture Weights and Ablation Calibration.** The pretraining mixture comprised 45% CZ CELLxGENE & HCA, 45% scBaseCount, and 10% WikiCrow, trained for one epoch over the CZ CELLxGENE & HCA and scBaseCount corpora. For fine-tuning, preliminary experiments showed that small datasets should be upweighted to avoid being overwhelmed by larger datasets during optimization. We therefore upweighted all genetic perturbation datasets and Dong PBMC by 10 _×_ , downsampled TISCH2 Cohorts by 2 _×_ because its clinical samples are noisier than controlled cell-line experiments, and sampled all remaining datasets at 1 _×_ . We fine-tuned for 13,000 steps, chosen such that 1 _×_ data is seen approximately once, 10 _×_ data approximately ten times, and half of TISCH2 Cohorts once. Because fine-tuning covers approximately one epoch for most data, we tuned hyperparameters to minimize converged training loss at 13,000 steps. 

**Training Setup and Hardware Infrastructure.** CellGemma is fine-tuned from a Gemma 4 instruction-tuned checkpoint. During fine-tuning, all backbone parameters and expanded vocabulary embeddings receive full gradient updates jointly without any parameter freezing. 

To eliminate padding overhead across variable-length single-cell prompts, we implement dense sequence packing with a maximum context window of 16,384 tokens. Models are optimized using LaProp ( _𝛽_ 1 = 0 _._ 95, _𝛽_ 2 = 0 _._ 995, _𝜖_ = 10<sup>_−_30</sup> ) with zero weight decay ( _𝜆_ = 0 _._ 0), global gradient norm clipping, and a base learning rate of _𝜂_ = 5 _×_ 10<sup>_−_4</sup> . Training follows a linear warmup schedule over 100 steps followed by cosine learning rate decay from 5 _×_ 10<sup>_−_4</sup> down to 5 _×_ 10<sup>_−_5</sup> at a global batch size of 256 sequences ( _∼_ 4 _._ 19 _×_ 10<sup>6</sup> tokens per step). Models are trained in bfloat16 mixed precision for activations while maintaining float32 master weights and optimizer state accumulators. Distributed 

25 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table M.2** _|_ **Conditioning schema and prompt signatures across baseline shift formulations in CellGemma.** Comparative prompt structure for the exact same sample (Infigratinib in LoVo cells, Table M.1). In each setting, experimental metadata and the unperturbed baseline cell sentence ( **Source:** ) remain identical, while the natural language instruction, the injected in-prompt prior field, and the alternating signed target sequence adapt to the specified baseline shift **Δ**<sup>¯</sup> . For combinatorial perturbations, the linear additive prior ( **Δ**<sup>¯</sup> additive = **Δ**<sup>¯</sup> pert _,𝑝_ 1 + **Δ**<sup>¯</sup> pert _,𝑝_ 2) follows the same schema with the label `Mean Additive prediction:` . 

**1. Unconditioned Control Prediction** ( **Δ**<sup>¯</sup> = **0** ) _Generalization regime: Zero-shot fallback / Unseen perturbations_ 

**Task instruction:** Given the stated experimental parameters, estimate the transcriptional adaptation of the single-cell sample, as represented by the cell sentence in ‘Source:’, in response to the perturbation. **In-prompt prior field:** _[Omitted]_ 

**Target response sequence:** +RPS12 -MT-ND1 +RPS3 -MT-CO3 +RPS18 -GMDS +NPM1 -PTPRK +RPLP2 -SLC38A2 ... 

**2. Perturbation-Specific Prior** ( **Δ**<sup>¯</sup> pert) _Generalization regime: Unseen contextual combinations_ 

**Task instruction:** Infer the transcriptional shifts in the single-cell sample, using ‘Source:’ as a reference, upon treatment with the given perturbation under the defined conditions. You are given the mean perturbation prediction in ‘Mean Perturbation prediction:’ and you need to predict the residual. 

**In-prompt prior field (** **`Mean Perturbation prediction:` ):** MYO1E PABPC1 MT-ND4 MT-ND5 EPS8 PDE4D MT-ATP6 HSPD1 MT-CO1 NCL ... 

**Target response sequence:** +RPS6 -SLC7A11 +RPS12 -NFIB +RPLP2 -GMDS +RPS8 -PTPRK +RPS19 -RAP1B 

**3. Cell-Line-Specific Prior** ( **Δ**<sup>¯</sup> cell) _Generalization regime: Unseen perturbations and MoAs_ 

**Task instruction:** Infer the transcriptional shifts in the single-cell sample, using ‘Source:’ as a reference, upon treatment with the given perturbation under the defined conditions. You are given the mean cell line reactivity prediction in ‘Mean Cell Line prediction:’ and you need to predict the residual from that mean to the true final expression. 

**In-prompt prior field (** **`Mean Cell Line prediction:` ):** MT-ND4 MT-ND5 MYO1E PABPC1 MT-ATP6 MTCO1 EPS8 PDE4D RPS6 HSPD1 ... 

**Target response sequence:** +NCL -SLC7A11 +RPS12 -MT-CO3 +RPS3 -GMDS +RPS18 -PTPRK +RPLP2 -NFIB ... 

**4. Dataset-Wide Global Prior** ( **Δ**<sup>¯</sup> global) _Generalization regime: Unseen cell lines / Universal background prior_ 

**Task instruction:** Using the details below, predict the gene expression changes in the single-cell sample, as represented by the cell sentence in ‘Source:’, following treatment with the specified perturbation. You are given the dataset-wide average prediction in ‘Mean Global prediction:’ and you need to predict the residual from that mean to the true final expression. 

**In-prompt prior field (** **`Mean Global prediction:` ):** MT-ND4 MT-ND5 MYO1E PABPC1 MT-ATP6 MT-CO1 EPS8 PDE4D RPS6 HSPD1 ... 

**Target response sequence:** +RPS12 -MT-ND1 +RPS3 -MT-CO3 +NCL -GMDS +RPS18 -PTPRK +RPLP2 -SLC38A2 ... 

training is executed on Google Cloud Tensor Processing Unit (TPU) v5p accelerator pods configured in an `8x8x8` 3D torus topology (512 chips). For evaluation, we run inference with CellGemma using stochastic temperature sampling ( _𝑇_ = 0 _._ 7). 

26 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table M.3** _|_ **Structured multi-turn conversational prompt with STRING interactome conditioning and target response in CellGemma.** An illustrative example from the Norman CRISPRa benchmark ( _BCL2L11_ in K562 cells), drawn directly from the dataset. The prompt integrates a natural language task instruction, serialized PPI interactome triples from STRING, functional gene description, cellular metadata, unperturbed baseline cell sentence ( **Source:** ), and the population baseline prior ( **Mean Cell Line prediction:** ), conditioning CellGemma to predict the residual response sequence ( **Target:** ). 

##### **User Prompt** 

Infer the transcriptional shifts in the single-cell sample, using ‘Source:’ as a reference, upon treatment with the given perturbation under the defined conditions. You are given the mean cell line reactivity prediction in ‘Mean Cell Line prediction:’ and you need to predict the residual from that mean to the true final expression. **Gene activation:** BCL2L11 BCL2L11 functional BCL2L2 BCL2L11 functional BCL2A1 BCL2L11 functional MCL1 BCL2L11 functional BCL2L1 BCL2L11 functional DYNLL1 BCL2L11 functional BCL2 BCL2L11 functional BAX BCL2L11 functional BAK1 BCL2L2 functional MCL1 

**Gene description:** The BCL2L11 gene encodes the pro-apoptotic protein BIM, a key regulator of programmed cell death crucial for maintaining tissue health and eliminating damaged cells through interactions with other Bcl-2 family proteins and pathways like autophagy... 

##### **Cell name:** K562 

**Cell line description:** The K562 cell line is a non-adherent, immortalized human chronic myeloid leukemia (CML) cell line, established from a patient in blast crisis... 

**Source:** MT-CO3 RPLP1 RPL19 MT-CO2 MT-CO1 RPS27 RPL13A RPS29 EEF1A1 RPS12 ... **Mean Cell Line prediction:** MT-CO3 RPLP1 MT-CO2 RPL19 MT-CO1 RPS27 RPL13A EEF1A1 RPS29 FTL ... **Target:** 

##### **CellGemma Response** 

+BCL2L11 -OR10A4 +DDX4 -FZD6 +FAT3 -MEOX1 +GUCY2F -MLANA +LCN1 -PTPN3 ... 

#### **M.1.3. Expression Reconstruction Decoder** 

To map discrete outputs generated by CellGemma ( _e.g._ , signed residual response sequences **s** res) back into continuous single-cell gene expression profiles **y** ^pert _∈_ R<sup>_𝐺_</sup> , we implement an expression reconstruction decoder. The decoder evaluates each gene individually: genes specified in the generated sequence are assigned continuous residual shifts predicted by the MLP, unpredicted genes remain at their baseline values ( _𝛿_<sup>^</sup> res _,𝑔_ = 0), and an exponential activation prevents expression values from becoming negative. 

**Feature Representation and Reconstruction Architecture.** For each gene _𝑔_ in the generated residual response sequence **s** res, we construct a 12-dimensional feature vector **f** _𝑔 ∈_ R<sup>12</sup> composed of four sequence-level DEG features (directional sign +1 or _−_ 1, predicted rank position _𝑟𝑔 ∈{_ 1 _,_ 2 _, . . . }_ , and total predicted DEG counts _𝑁_ up _, 𝑁_ down) alongside an 8-dimensional one-hot encoding of the conditioning task type (identifying which baseline prior regime, such as perturbation mean, cell-line 

27 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

mean, or global mean, was supplied in the prompt). For standard perturbation prediction, the reference baseline is the unperturbed control profile ( **x** base = **x** ctrl), whereas for residual response prediction, it incorporates the population-level mean perturbation shift ( **x** base = max( **0** _,_ **x** ctrl + **Δ**<sup>¯</sup> )). The network concatenates the scalar reference baseline expression _𝑥_ base _,𝑔 ∈_ R with **f** _𝑔_ to form a 13-dimensional input vector [ **f** _𝑔, 𝑥_ base _,𝑔_ ] _∈_ R<sup>13</sup> , applies 1D Batch Normalization, and passes the normalized representation through three fully connected hidden layers of 32 units each with rectified linear unit (ReLU) activations, followed by a linear output projection that maps to an unconstrained raw residual shift _𝛿_<sup>˜</sup> res _,𝑔_ = MLP(BatchNorm([ **f** _𝑔, 𝑥_ base _,𝑔_ ])). 

**Non-Negative Exponential Bounding.** To guarantee that predicted expression values satisfy biological non-negativity ( _𝑦_ ^pert _,𝑔_ = _𝑥_ base _,𝑔_ + _𝛿_<sup>^</sup> res _,𝑔 ≥_ 0), the network applies a bounded exponential activation function to map this unconstrained shift _𝛿_<sup>˜</sup> res _,𝑔_ to the bounded residual shift _𝛿_<sup>^</sup> res _,𝑔_ : 



<!-- Start of picture text -->
⎧⎪<br>𝛿 ˜res ,𝑔 if 𝛿 ˜ res ,𝑔 >  0<br>𝛿 ^res ,𝑔 = ⎨⎪⎩( 𝑥 base ,𝑔 +  𝜖 ) (︂exp (︂ 𝑥 base 𝛿 ˜res ,𝑔,𝑔 + 𝜖 )︂ − 1)︂ if 𝛿 ˜ res ,𝑔 ≤ 0 (M.9)<br><!-- End of picture text -->

where _𝜖_ = 10<sup>_−_6</sup> prevents numerical instability. For negative shifts ( _𝛿_<sup>˜</sup> res _,𝑔 ≤_ 0), Equation (M.9) bounds the maximum downregulation by _−𝑥_ base _,𝑔_ , ensuring _𝑦_ ^pert _,𝑔 ≥_ 0 strictly holds in both standard and residual prediction modes. For genes omitted from the predicted residual response sequence, _𝛿_ ^res _,𝑔_ = 0, preserving baseline reference expression. Continuous profiles are assembled across all _𝐺_ = 19 _,_ 881 genes as **y** ^pert = **x** base + **_𝛿_**<sup>^</sup> res. 

**Asymmetric Loss Function and Decoder Training.** The reconstruction MLP is trained using an asymmetric Mean Squared Error (MSE) loss that penalizes overprediction of perturbation effect magnitude: 



<!-- Start of picture text -->
𝐺<br>𝛼<br>if |𝛿 ^ res ,𝑔| > |𝛿 res ,𝑔|<br>ℒ recon = 𝐺 1 ∑︁ 𝑤𝑔 (︁ 𝛿 ^res ,𝑔 − 𝛿 res ,𝑔 )︁2  , where 𝑤𝑔 = 1 . 0 otherwise (M.10)<br>𝑔 =1 {︃<br><!-- End of picture text -->

where _𝛿_ res _,𝑔_ = _𝑦_ pert _,𝑔 − 𝑥_ base _,𝑔_ is the ground-truth expression shift from the reference baseline, and _𝛼_ = 50 is the overprediction penalty weight (Section A.3.2). Because sequencing depth normalization targets ( _𝑆_ , Table M.4) and baseline expression distributions vary across sequencing platforms and assay types, a separate reconstruction decoder is trained independently for each dataset (and for each cell line within the genome-scale Nadig & Replogle Perturb-seq CRISPRi screens) strictly on its respective training partition across all applicable baseline prior conditioning regimes. Decoder parameters are optimized over ground-truth differential gene sequences for 1 epoch using the Adam optimizer with a learning rate of 10<sup>_−_3</sup> and a mini-batch size of 4,096 gene-level instances. 

**Holdout Reconstruction Evaluation.** To evaluate the standalone fidelity of the expression reconstruction decoder, the model is trained and evaluated directly on ground-truth residual response sequences paired with their original numerical expression values (Figure A.4). Reconstructed continuous profiles demonstrate high fidelity across held-out perturbations, maintaining strong linear correlation ( _𝑟 ≥_ 0 _._ 69) and high coefficients of determination ( _𝑅_<sup>2</sup> up to 0 _._ 97) across held-out evaluation splits. 

28 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

### **M.2. Data** 

#### **M.2.1. Datasets & Pretraining Corpora** 

To train and evaluate CellGemma across diverse biological contexts and perturbation classes, we curated 10 primary single-cell and bulk perturbation datasets alongside 2 foundational pretraining corpora (totaling 12 datasets), spanning over 564 million single cells and bulk transcriptomic profiles, supplemented during pretraining by an auxiliary knowledge base (WikiCrow). Standardized preprocessing parameters, pseudobulk aggregation neighborhood sizes, and sequencing depth normalization targets for each dataset are summarized in Table M.4. The composition of the two-stage training corpus and the biological and pharmacological diversity of the perturbation corpus are shown in Figures A.1 and A.2. 

**Chemical Perturbation Screens.** Small-molecule screening datasets profile cellular transcriptomic responses, compound MoA classes, and cancer cell line viability across extensive chemical libraries and dosage ranges: 

- **Tahoe-100M.** A high-throughput single-cell RNA sequencing (scRNA-seq) chemical screen of diverse human cancer cell lines exposed to a wide panel of small-molecule drugs at varied concentrations [68]; perturbations were resolved via combinatorial barcoding and cell lines of origin via genetic demultiplexing. Profiles are paired with plate-matched vehicle controls to account for technical batch effects and carrier solvent variation. 

- **SciPlex 3.** A chemical transcriptomics screen of A549 lung adenocarcinoma, K562 chronic myelogenous leukemia, and MCF7 breast cancer cell lines treated with small molecules across multiple doses [53]. Compounds are grouped into curated MoA classes, enabling evaluation of compound class generalization; profiles are paired with cell-line-matched vehicle controls. 

- **EmeraldBay.** A single-cell cancer drug screen capturing transcriptional responses to targeted small molecules and combination therapies in cancer cell lines, paired with vehicle controls [57]. Only small molecule perturbations in EmeraldBay are used in CellGemma training. 

- **LINCS L1000.** A bulk Connectivity Map (CMap) resource covering thousands of small molecules across a broad panel of human cancer cell lines [54]. The assay measures a reducedrepresentation landmark gene space with computationally inferred full transcriptomes, annotated by compound, dose, treatment duration, and cell line, and paired with plate-matched vehicle controls. 

**Genetic Perturbation Screens.** Functional genomics datasets profile transcriptional shifts induced by targeted CRISPRa and CRISPRi. 

- **Norman Combinatorial CRISPRa.** A CRISPRa Perturb-seq screen in K562 erythroleukemia cells profiling single and pairwise combinatorial activations of transcription factors and signaling mediators, characterizing epistatic genetic interactions [36]. Profiles are paired with batchmatched non-targeting sgRNA controls. 

- **Nadig & Replogle Perturb-seq.** Genome-scale single-cell CRISPRi screens of essential and non-essential gene knockdowns across HepG2 hepatocellular carcinoma, Jurkat T-cell leukemia, K562 erythroleukemia, and RPE1 retinal pigment epithelial cells [35, 41], paired with batch-matched non-targeting sgRNA controls. 

- **Virtual Cell Challenge (2025 Edition).** A benchmark from the 2025 Virtual Cell Challenge (VCC 2025) profiling single-gene knockdowns in human embryonic stem cells [44] for predicting responses to novel knockdowns and matched non-targeting control profiles. 

29 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Immune Stimulation and Tumor Microenvironment Cohorts.** Single-cell cytokine screens and clinical cohorts profile immune cell activation, donor heterogeneity, and _in vivo_ microenvironment states: 

- **Parse 10M PBMC.** A split-pool combinatorial scRNA-seq screen of PBMCs from multiple human donors exposed to an extensive panel of cytokines [37]. Profiles are annotated by cell type, donor, and cytokine condition and paired with donor- and cell-type-matched vehicle controls. 

- **Dong PBMC.** A single-cell screen of PBMC subpopulations from multiple donors under single and combinatorial cytokine treatments [15], annotated by donor, cell type, and stimulation condition and paired with unstimulated baseline control cells. 

- **TISCH2 Cohorts.** Patient tumor microenvironment scRNA-seq profiles from the Tumor Immune Single-cell Hub (TISCH2 Cohorts) [18] under clinical therapies, paired with biologically matched baseline tumor profiles. The 20 clinical cohorts are partitioned into 11 training cohorts (within-study single-cell holdouts) and 9 held-out test cohorts (cross-study zero-shot transfer; Table A.1). 

**Pretraining Corpora and Knowledge Base.** To establish foundational transcriptomic representations and biological context prior to perturbation fine-tuning, CellGemma leverages 2 large-scale pretraining corpora: 

- **CZ CELLxGENE & HCA.** A single-cell pretraining corpus aggregating 717 curated public scRNA-seq datasets across diverse human tissues, primary cell types, and developmental stages from CZ CELLxGENE Discover and the Human Cell Atlas (HCA) [38, 40, 42], providing exposure to baseline expression distributions, cell-type-specific co-expression modules, and natural cell-state variation across healthy and diseased tissues. 

- **scBaseCount.** A multi-species single-cell gene expression corpus spanning 24 species and 10 single-cell task distributions, covering human and model organism transcriptomic atlases [66]. 

In addition, pretraining incorporates **WikiCrow** , an auxiliary knowledge base of literature-derived functional gene summaries for protein-coding genes [51], providing textual context on gene function, biological pathways, and disease associations. 

#### **M.2.2. Preprocessing Pipeline** 

To translate heterogeneous single-cell and bulk perturbation assays into a standardized representation for foundation modeling, we established a unified data curation and preprocessing framework. This framework standardizes gene feature representations, aggregates single cells into pseudobulks, normalizes sequencing depth, pairs perturbed profiles with biologically matched baseline controls via OT, and filters conditions by transcriptional response magnitude. The dataset-specific preprocessing parameters and in-prompt target gene selection thresholds are summarized in Table M.4. 

**Gene Feature Alignment and Matrix Validation.** To establish a common coordinate system across disparate sequencing platforms and experimental technologies, expression features are standardized against a curated protein-coding gene vocabulary containing _𝐺_ = 19 _,_ 881 canonical HGNC gene symbols. Ensembl identifiers and alias gene symbols are mapped to uppercase HGNC symbols, filtering out non-coding transcripts and unmapped genomic features. 

**Pseudobulking.** scRNA-seq profiles are inherently sparse and subject to technical noise, low capture efficiency, and transcript dropout. To boost signal-to-noise ratio while preserving intra-condition 

30 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table M.4** _|_ **Dataset curation and preprocessing parameters across perturbation classes.** Summary of standardized preprocessing specifications for each primary perturbation dataset, including pseudobulk neighborhood aggregation size ( _𝑘_ ), library size depth normalization targets, and DEG response selection thresholds. Clinical cohorts in TISCH2 Cohorts were pre-normalized in the source database. 

|**Dataset**|**Perturbation Class**|**_𝑘_**|**Target Library Depth**|**DEG Selection Threshold**|
|---|---|---|---|---|
|Tahoe-100M|Single-cell Chemical|20|1,543|Wilcoxon Score _≥_4_._2|
|EmeraldBay|Single-cell Chemical|20|1,988|Wilcoxon Score _≥_3_._0|
|SciPlex 3|Single-cell Chemical|10|1,063|Wilcoxon Score _≥_3_._7|
|LINCS L1000|Bulk Chemical|–|–|_|_LFC_| ≥_2_._0|
|Norman Combinatorial CRISPRa|Single-cell Genetic|3|12,441|Wilcoxon Score _≥_4_._2|
|Nadig & Replogle Perturb-seq|Single-cell Genetic|3|12,142|Wilcoxon Score _≥_3_._7|
|Virtual Cell Challenge|Single-cell Genetic|3|52,343|Wilcoxon Score _≥_3_._7|
|Parse 10M PBMC|Single-cell Cytokine|3|52,998|Wilcoxon Score _≥_3_._7|
|Dong PBMC|Single-cell Cytokine|3|2,856|Wilcoxon Score _≥_3_._0|
|TISCH2 Cohorts|Single-cell Clinical|–|–|Wilcoxon Score _≥_4_._2|



biological heterogeneity, single cells within each experimental condition are aggregated into variancepreserving micro-pseudobulks via balanced _𝑘_ -means clustering in PCA space. For each condition containing _𝑁_ cells cells, we compute _𝑑_ = 50 principal components ( _𝑑 ≤_ min( _𝑁_ cells _, 𝐺_ ) _−_ 1) and partition cells into _𝑀_ = _⌊𝑁_ cells _/𝑘⌋_ non-overlapping clusters of equal size _𝑘_ ( _𝑘 ∈_ [3 _,_ 20], Table M.4) via linear sum assignment on pairwise Euclidean distance matrices. Raw count vectors within each cluster _𝒮𝑚_ are aggregated by summation: 



<!-- Start of picture text -->
x pseudo ,𝑚 = ∑︁ x 𝑖 (M.11)<br>𝑖∈𝒮𝑚<br><!-- End of picture text -->

The neighborhood aggregation size _𝑘_ for each dataset was calibrated across three complementary criteria: ensuring unambiguous rank ordering across top-expressed genes by delaying expression ties in cell sentences, accumulating robust counts across low-abundance transcripts relative to per-cell sequencing depth, and balancing technical noise reduction against sample retention to preserve statistical power. Conditions yielding fewer than 3 pseudobulks are discarded to maintain statistical validity. 

**Count-Depth Normalization and Logarithmic Transformation.** Aggregated pseudobulk expression vectors are normalized for sequencing depth variations by scaling total counts per profile to a target library size _𝑆_ (dataset-specific median library size, Table M.4), followed by a natural log(1 + _𝑥_ ) transformation. 

**OT Control Pairing.** Constructing single-cell residual training targets requires pairing each perturbed pseudobulk with a baseline-matched unperturbed control to reduce nuisance cell-state variation [10, 15]. Prior to PCA and OT, control pseudobulks are sampled uniformly at random without replacement when _𝑀_ 2 _> 𝑀_ 1, or with replacement when _𝑀_ 2 _< 𝑀_ 1, independent of **Y** pert to ensure equal cardinality ( _𝑀_ 2 = _𝑀_ 1). Rather than pairing randomly within this pool, we establish a bijective OT map between perturbed pseudobulks **Y** pert _∈_ R<sup>_𝑀_1</sup><sup>_×𝑑_</sup> and matched control pseudobulks **X** ctrl _∈_ R<sup>_𝑀_1</sup><sup>_×𝑑_</sup> in 50-dimensional PCA space. We solve the entropy-regularized Kantorovich OT problem via the Sinkhorn algorithm with cost matrix **C** _𝑖𝑗_ = _‖_ **y** _𝑖 −_ **x** _𝑗‖_ 2<sup>2andregularizationparameter</sup> _𝜖_ = 0 _._ 05 _·_ **C**<sup>¯</sup> . Discrete deterministic 1-to-1 pairings are extracted via linear sum assignment on the negative transport plan, yielding paired control-perturbation tuples ( **x** ctrl _,𝑖,_ **y** pert _,𝑖_ ). Since test-time inference receives only unperturbed control profiles **x** ctrl and training-derived priors **Δ**<sup>¯</sup> without access to **y** pert, and all evaluation metrics (Section M.3.3) operate on unordered condition populations or condition means rather than cell-level pairs, OT pairing does not introduce test-set leakage; 

31 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

consistent with this, ablation experiments replacing OT with random pairing yield similar held-out benchmark accuracy. 

**Differential Expression Analysis and Quality Filtering.** For each perturbation condition relative to its matched control baseline, we perform two-sided Wilcoxon rank-sum tests across all _𝐺_ genes to compute test statistics, LFCs (LFC _𝑔_ = _𝑦_ ¯pert _,𝑔 − 𝑥_ ¯ctrl _,𝑔_ ), and Benjamini-Hochberg False Discovery Rate (FDR) adjusted _𝑞_ -values. To prevent inactive conditions (such as sub-therapeutic doses or non-functional guide RNAs) from producing identity mappings, conditions are filtered across two quality control (QC) regimes (detailed dataset-by-dataset rationale in Table A.2): filtered screens require conditions to pass calibrated Wilcoxon effect scores ( _≥_ 3 _._ 0 to 4 _._ 2) or absolute LFCs ( _|_ LFC _| ≥_ 2 _._ 0) to isolate genuine transcriptional shifts, whereas targeted screens and standardized benchmarks bypass filtering. The DEG selection thresholds in Table M.4 determine which genes enter each target residual sequence ( **s** res) for every dataset. 

#### **M.2.3. Holdout Splits & Generalization Regimes** 

To evaluate model generalization across distinct biological dimensions, we establish seven benchmark splits. For each benchmark split, the corresponding baseline prior supplied at inference is detailed in Section M.1.1. 

1. **Unseen Cell Lines and Lineages:** entire cell lines or primary tissues are withheld to evaluate zero-shot transfer to unobserved cellular backgrounds; 

2. **Unseen Donors:** cells from independent biological donors (human PBMC donors) are held out to test generalization across genetic backgrounds and donor heterogeneity; 

3. **Unseen MoAs and Pathways:** entire compound classes or gene regulatory networks are withheld to test functional generalization; 

4. **Unseen Perturbations:** individual small molecules, CRISPR knockdowns, or cytokines are withheld to test prediction on novel chemical structures or genetic targets; 

5. **Unseen Contextual Combinations:** specific cell-line _×_ perturbation pairings are withheld while observing individual components in other training contexts; 

6. **Combinatorial Multi-Target Perturbations:** multi-gene CRISPR activations and multidrug combinations are evaluated across three difficulty tiers: both targets seen individually during training, one target seen, or both targets unseen; 

7. **Clinical Cohorts:** patient samples in TISCH2 Cohorts are evaluated across both _cross-study_ holdouts (9 unseen clinical cohorts testing zero-shot transfer across tumor indications) and _within-study_ holdouts (reserving 30% of cells across 11 training cohorts for evaluation; complete cohort breakdown and clinical metadata in Table A.1). 

**Cross-Dataset Holdout Harmonization.** Because a single multi-task CellGemma is co-trained across all 10 datasets and evaluated across all 32 settings, independent per-dataset splitting would leak held-out test entities from one screen into another’s training set. To mitigate cross-dataset leakage, we enforce bidirectional global holdout synchronization within each modality prior to training: 

- **Chemical Perturbation Screens:** Cell lines and compounds are canonicalized via normalized names and canonical SMILES (decomposing combinations into constituent compounds). Across the four screens, we form global test unions of held-out compounds (spanning unseen drugs and unseen mechanism-of-action classes) and cell lines, projecting them back onto each dataset. Any entity held out in one screen is reassigned from train to test in all other screens where assayed, preserving biological sample count while mitigating cross-dataset leakage. 

32 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

- **Genetic Perturbation Screens:** Gene targets are mapped to canonical HGNC symbols and synchronized around a master evaluation pool anchored on the fixed Virtual Cell Challenge and Norman Combinatorial CRISPRa benchmark splits. All single-gene or combinatorial test targets from Virtual Cell Challenge or Norman Combinatorial CRISPRa, plus the held-out Nadig & Replogle Perturb-seq knockdown pool, are quarantined into the test partition across all four Nadig & Replogle Perturb-seq cell lines to reduce cross-dataset leakage into Nadig & Replogle Perturb-seq training. Three gene symbols (ARID1A, PTPN1, TGFBR2) present in the fixed public Virtual Cell Challenge CRISPRi knockdown training split are retained in Norman Combinatorial CRISPRa to preserve external benchmark comparability. Because Virtual Cell Challenge profiles loss-of-function knockdowns ( `Gene knockdown` ) whereas Norman Combinatorial CRISPRa profiles gain-of-function activations ( `Gene activation` ), no identical perturbation overlaps across splits; moreover, these three symbols appear in zero conditions of the Norman Combinatorial CRISPRa _both-genes-unseen_ or Nadig & Replogle Perturb-seq test splits and in only 4 of 89 conditions in Norman Combinatorial CRISPRa _one-gene-seen_ , where TGFBR2 is already a seen gene in Norman Combinatorial CRISPRa training and excluding all 4 conditions does not affect CellGemma Pearson Δ (0 _._ 495 _vs._ 0 _._ 493). 

- **Cytokine Stimulations and Clinical Cohorts:** Cytokine ligands across Parse 10M PBMC and Dong PBMC are mapped to encoding HGNC symbols ( _e.g._ , `IFN-beta` and `IFNb` _→_ IFNB1). Both screens synchronize their unseen cell-type holdout on the CD4<sup>+</sup> T-cell compartment ( `CD4 Naive` , `CD4 Memory` , `Treg` in Parse 10M PBMC; `CD4 T` in Dong PBMC) and share IL-6 (IL6) as a deterministic zero-shot cytokine anchor; the remaining 19 unseen cytokines in Parse 10M PBMC are sampled strictly from ligands with zero overlap with Dong PBMC training perturbations. Clinical TISCH2 Cohorts comprise primary patient tumor biopsies partitioned at the cohort level (Table A.1), sharing no immortalized cell lines or donors with the _in vitro_ screens. 

**Pretraining Cutoff and Overlap Verification.** To verify that model performance does not reflect memorization from base language model pretraining, we evaluated potential overlap between CellGemma and Gemma 4 pretraining data. The Gemma 4 backbone was pretrained on data with a cutoff of January 2025 [59]; the Tahoe-100M [68], Virtual Cell Challenge [44], and EmeraldBay [57] datasets were released after this date, and the prospective experimental validation (Section 3) was conducted after it. The 19,881 gene tokens are randomly initialized at the start of CellGemma training, so their representations are learned from our single-cell and perturbation corpora. Finally, a word-level _𝑛_ -gram overlap analysis (13-grams, or 11-grams for shorter examples, combining _𝑛_ -gram containment and subword edit similarity checks) comparing our training data against the Gemma 4 pretraining corpus observed zero overlap. 

### **M.3. Evaluation** 

#### **M.3.1. Baselines & Empirical Upper Bound** 

To contextualize the performance of CellGemma and establish empirical reference points for cellular response modeling, we evaluate simple non-learned baselines alongside an empirical upper bound: 

**Unperturbed Control Baseline.** As a non-responsive baseline, the unperturbed control predictor assumes zero perturbation effect ( **Δ**<sup>¯</sup> = **0** ), outputting the paired control cell’s unperturbed expression profile **y** ^ = **x** ctrl<sup>(</sup><sup>_𝑐,𝑝,𝑖_)</sup> . This establishes the lower performance bound corresponding to predicting no biological change. 

33 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Mean-Shift Baseline.** Rather than predicting a static mean vector that collapses cellular heterogeneity, a mean-shift predictor applies a pre-computed population-level shift vector **Δ**<sup>¯</sup> directly to the individual test control cell **x**<sup>(</sup><sup>_𝑐,𝑝,𝑖_)</sup> : ctrl 



<!-- Start of picture text -->
y ^ =  x ctrl ( 𝑐,𝑝,𝑖 ) + Δ ¯ (M.12)<br><!-- End of picture text -->

Crucially, this evaluates the split-dependent empirical shift formulations defined in Section M.1.1: the perturbation-specific shift ( **Δ**<sup>¯</sup> pert _,𝑝_ , Equation (M.4)), the cell-line-specific shift ( **Δ**<sup>¯</sup> cell _,𝑐_ , Equation (M.5)), the global shift ( **Δ**<sup>¯</sup> global, Equation (M.6)), and, for combinatorial perturbations where both constituent targets are observed during training ( _e.g._ , Norman Combinatorial CRISPRa _both genes seen_ ), the linear additive combination shift ( **Δ**<sup>¯</sup> additive, Equation (M.7)) [3] (when one or both targets are withheld from training, full two-target addition is not applicable). Adding **Δ**<sup>¯</sup> directly to individual control profiles preserves baseline cell-to-cell variance, generating predicted single-cell distributions for distributional evaluation ( _e.g._ , MMD and Wasserstein distance). By effectively setting **_𝛿_** res = **0** , these baselines test whether CellGemma captures genuine single-cell variation and non-additive interactions beyond population averages. 

**Split-Half Replicate Upper Bound.** To establish an empirical performance ceiling that reflects intrinsic biological noise and experimental variability, we evaluate a split-half replicate upper bound. For each perturbation condition, observed ground-truth perturbed cells are randomly partitioned into two equal halves: one half is treated as the pseudo-prediction while the remaining half serves as the ground-truth evaluation reference. Evaluating this empirical upper bound under identical metrics quantifies the maximum expected concordance between independent samples from the same biological distribution. 

#### **M.3.2. Benchmark Models** 

To benchmark CellGemma against existing methods for transcriptional perturbation response modeling, we implement and evaluate a diverse suite of machine learning architectures spanning from linear models to foundation models. All models are trained and evaluated over the identical _𝐺_ = 19 _,_ 881 canonical protein-coding gene vocabulary used by CellGemma without subsetting to HVGs, ensuring direct comparability across all benchmark regimes. Trainable models are optimized using Adam or AdamW, with hyperparameters tuned per model and dataset. All prediction architectures, graph networks, and downstream state-transition heads are retrained on our standardized benchmark training splits, with frozen pre-trained weights retained strictly for upstream embedding backbones ( _e.g._ , Tx1-3B, STATE-SE 600M, ESM-2). 

**Tx1-3B with Retrained STATE-ST Prediction Head.** Tx1 (Tx1-3B) [16] is a 3-billionparameter transcriptomic foundation model that pre-trains a transformer encoder over large-scale single-cell transcriptomic corpora. It tokenizes binned non-zero gene expression and extracts an _𝐿_ 2-normalized _𝑑_ = 2 _,_ 560-dimensional cell embedding via its [ `CLS` ] token. For perturbation response modeling, frozen Tx1 cell representations are coupled with a retrained State Transition (STATE-ST) prediction head [2]. The STATE-ST module projects sets of basal control embeddings alongside categorical perturbation indicators into a shared hidden dimension ( _𝑑_ hidden = 768). Conditioned representations are processed by an 8-layer bidirectional transformer with permutation-invariant attention over unordered cell sets, followed by an output MLP with non-negative ReLU activations predicting absolute expression in R<sup>_𝐺_</sup> . The prediction head is retrained on empirical control cell sets to match post-perturbation cellular distributions under MMD loss. 

34 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**STATE (STATE-SE 600M with Retrained STATE-ST Prediction Head).** STATE [2] is a cell-set foundation model that predicts perturbation responses at the distribution level: rather than processing single cells in isolation, it operates over sets of unperturbed control cells and models collective distributional shifts. Single cells are encoded using the pre-trained State Embedder (STATESE 600M), which maps expressed genes via ESM-2 protein embeddings and soft count encodings into a dense _𝑑_ = 2 _,_ 048-dimensional cell representation via its [ `CLS` ] token. Unperturbed control cell embeddings are coupled with the identical retrained STATE-ST prediction head, categorical condition parameterization, and MMD objective described for Tx1-3B, adjusting only the input projection layer from _𝑑_ = 2 _,_ 560 to _𝑑_ = 2 _,_ 048. 

**scGPT.** A generative pretrained transformer for single-cell biology, scGPT [13] is pretrained with self-supervised generative objectives across large-scale single-cell transcriptomic atlases using a 12-layer transformer encoder backbone ( _𝑑_ model = 512, 8 attention heads). For perturbation response modeling, the architecture conditions unperturbed basal control cells on target perturbations through tripartite additive input embeddings. Each gene token is embedded by summing: (1) a learned gene identity token embedding with Layer Normalization, (2) a continuous expression value embedding projected through a two-layer MLP with Layer Normalization, and (3) a categorical perturbation indicator embedding distinguishing perturbed target genes from unperturbed background genes ( **e** _𝑔_ = **e** gene + **e** val + **e** pert _∈_ R<sup>512</sup> ). Contextualized token representations from the transformer encoder are decoded by an expression head (an MLP with LeakyReLU activations) projecting each gene representation to a scalar continuous prediction (512 _→_ 1). The model is fine-tuned to predict post-perturbation absolute expression profiles across the canonical protein-coding gene vocabulary under masked MSE loss. 

**TxPert.** A knowledge-graph-guided architecture [64], TxPert incorporates structured biological priors to predict transcriptional responses on unseen, out-of-distribution interventions. It encodes unperturbed basal expression profiles via an MLP ( _𝐺 →_ 512 _→_ 64) into a latent state **z** basal _∈_ R<sup>64</sup> . Perturbation targets are parameterized as learned node embeddings and propagated over prior biological networks using a 4-layer Graph Attention Network (GATv2; 2 attention heads, hidden dimension 128) projected to **z** pert _∈_ R<sup>64</sup> . For combinatorial interventions, target embeddings are aggregated via direct summation. Intervention-type-specific biological graphs guide message passing: gene knockdowns propagate over the GO biological process network, whereas small-molecule compounds are mapped to target gene products via drug–target interaction (DTI) annotations and propagated over the STRING PPI network. Basal and perturbation latents are integrated by element-wise addition ( **z** = **z** basal + **z** pert) and decoded by an MLP (64 _→_ 512 _→ 𝐺_ ) with non-negative activations to predict post-perturbation expression **y** ^ _∈_ R<sup>_𝐺_</sup> . The model is trained under a composite loss of MSE and full-expression cosine distance ( _𝑤_ cos = 0 _._ 5). While the original study evaluated configurations augmented with proprietary phenomic and transcriptomic knowledge graphs (such as Recursion’s PxMap and TxMap) [64], our benchmark evaluates the open-source implementation over public GO and STRING PPI networks, which may influence predictive performance. 

**GEARS.** A graph neural network designed to generalize to unseen single-gene knockdowns and combinatorial multi-gene perturbations [43]. It propagates intervention signals over two biological gene networks: (1) a GO graph capturing functional target similarity ( _𝐽>_ 0 _._ 1, _𝑘_ = 20), and (2) an empirical gene co-expression graph derived from unperturbed training cells ( _|𝑟| >_ 0 _._ 4, _𝑘_ = 20). A 2-layer MLP encodes baseline control profiles **x** ctrl into a latent cell state. Perturbation targets are represented as learned embeddings, propagated through a 1-layer Simple Graph Convolution (SGConv; _𝑑_ = 64) over the GO graph, summed for combinatorial perturbations, and fused with the cell state. In parallel, a 1-layer SGConv propagates representations over the co-expression graph ( _𝑑_ = 64). A composite decoder predicts the residual expression shift Δ **x** , which is added back to the 

35 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

baseline profile ( **y** ^ = **x** ctrl + Δ **x** _∈_ R<sup>_𝐺_</sup> ). GEARS is optimized using a composite objective combining a fourth-power polynomial reconstruction loss (( **y** _−_ **y** ^)<sup>4</sup> ) and a directional penalty term concordant with observed shifts relative to controls. 

**Rhaister.** A summary-statistic-based framework [57], Rhaister demonstrates that observed empirical statistics and regularized linear models can achieve competitive performance on perturbation screens with minimal computational overhead. It represents perturbation responses as condition-level delta vectors **Y** _𝑐,𝑡_ = **x** ¯ _𝑐,𝑡 −_ **x** ¯ _𝑐,_ ctrl relative to unperturbed vehicle controls and computes a two-way additive decomposition via ALS, **Y** _𝑐,𝑡 ≈_ **_𝜇_** + **u** _𝑡_ + **v** _𝑐_ , isolating shared perturbation effects **u** _𝑡_ and basal cell-type effects **v** _𝑐_ . For held-out conditions in observed cell lines (few-shot), target deltas are modeled via ridge regression with singular value decomposition (SVD) truncation across training cell lines, falling back to additive ALS predictions when treatment coverage is incomplete. For unseen cell lines (zero-shot, Rhaister-O), a diagonal ridge shrinkage model modulates the empirical perturbation mean by unperturbed baseline expression ( _𝑌_<sup>^</sup> _𝑐,𝑡,𝑔_ = _𝑌_<sup>¯</sup> _𝑡,𝑔_ + _𝛾𝑡,𝑔_ ( _𝑧𝑐,𝑔 − 𝑧_ ¯ _𝑔_ ), where _𝑧𝑐,𝑔_ = log(1 + _𝑅𝑐,𝑔_ )). Combinatorial interventions are predicted by linear superposition of single-perturbation deltas, and single-cell profiles are reconstructed by adding predicted deltas to unperturbed control cells ( **x** pred = **x** ctrl + **Δ**<sup>^</sup> _𝑐,𝑡_ ). 

**C2S-Scale 27B.** C2S-Scale [29, 42] reformulates single-cell perturbation modeling as natural language generation over rank-ordered gene tokens, using a causal decoder-only transformer (Gemma 2 27B architecture) initialized from the pre-trained C2S-Scale 27B checkpoint. Prompts are structured in a conversational format containing task instructions, perturbation metadata (compound identity, SMILES, concentration, or genetic targets), cellular context, and an unperturbed control cell sentence ( **Source:** ) with the top 1,000 expressed genes rank-ordered in descending expression. C2S-Scale autoregressively generates the corresponding post-perturbation sentence containing the top 1,000 expressed genes under next-token cross-entropy loss. Predicted gene sequences are mapped back to continuous expression profiles across all _𝐺_ = 19 _,_ 881 genes via a linear rank-to-expression calibration model ( _𝑦_ ^ _𝑔_ = _𝑤 ·_ log10(rank _𝑔_ ) + _𝑏_ ) fit per dataset on training rank-expression pairs, with unpredicted genes imputed from unperturbed control expression. 

**MLP.** As a standard deep learning baseline, the MLP regresses continuous post-perturbation gene expression directly from concatenated basal cellular profiles and unified perturbation representations: [ **x** ctrl _‖_ **v** pert] _∈_ R<sup>_𝐺_+</sup><sup>_𝑑_pert</sup> , with _𝑑_ pert = 2 _,_ 560 across all perturbation classes. Genetic targets and biologics (cytokines, antibodies) are encoded via 2,560-dimensional mean-pooled ESM-2 3B embeddings [31] (mean-pooled for combinations), while small molecules are encoded via 2,560-bit Morgan circular fingerprints (radius 2; averaged for combinations). The network comprises two hidden layers (1,024 units, ReLU activations) and an output linear layer projecting to R<sup>_𝐺_</sup> with non-negative clamping (max(0 _, ·_ )). The architecture is trained end-to-end under MSE loss. 

#### **M.3.3. Evaluation Metrics** 

We evaluate model performance across the holdout generalization regimes (Section M.2.3) by comparing predicted single-cell expression distributions against ground-truth experimental observations. Model text predictions are mapped to continuous expression vectors via the reconstruction decoder. Quantitative evaluation is structured around two complementary metric branches: (1) the **Top-** _𝐾_ **DEG** metrics branch, evaluating accuracy on condition-specific response drivers ( _𝐾 ∈{_ 10 _,_ 20 _,_ 50 _,_ 100 _}_ ); and (2) the **`cell-eval`** evaluation framework, evaluating per-perturbation genome-wide differential-expression metrics. 

36 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

#### **_M.3.3.1. Top-_** _𝐾_ **_DEG Evaluation Metrics_** 

To evaluate model performance on the primary biological drivers of cellular response without dilution from unperturbed background genes, the Top- _𝐾_ DEG branch isolates the top- _𝐾_ DEGs for each perturbation ( _𝐾 ∈{_ 10 _,_ 20 _,_ 50 _,_ 100 _}_ , ranked by ground-truth Wilcoxon test statistic or absolute LFC). All metrics in this branch are computed over these DEG-restricted subsets: 

- **Top-** _𝐾_ **Pseudobulk Coefficient of Determination (** _𝑅_ **DEG**<sup>2</sup><sup>**).**Measures the variance explained</sup> across the top- _𝐾_ DEGs between averaged ground-truth stimulated cell profiles **y** ¯real and averaged predicted profiles **y** ¯pred. 

- **Top-** _𝐾_ **MMD (MMDDEG).** Evaluates single-cell distribution alignment beyond mean profiles over key DEGs by subsampling single-cell populations ( _𝑁 ≤_ 500 cells per condition) and computing the MMD with a Radial Basis Function (RBF) kernel ( _𝛾_ = 1 _/𝐾_ ). 

- **Top-** _𝐾_ **Wasserstein Distance (** _𝑊_ 1 _,_ **DEG).** Quantifies OT cost between predicted and observed single-cell expression distributions by computing the multi-dimensional 1-Wasserstein distance via linear programming over top- _𝐾_ DEG coordinates on discrete uniform population distributions ( _𝑁 ≤_ 500 cells per condition). 

#### **_M.3.3.2. The_** **_`cell-eval` Metric Framework_** 

The `cell-eval` evaluation suite provides a standardized, multi-tiered framework for evaluating perturbation predictions across full genome-wide response signatures as well as global cross-perturbation geometric structures: 

- **Pearson** Δ **(** _𝑟𝛿_ **).** To isolate perturbation-induced responses from baseline control levels, `cell-eval` computes the Pearson correlation coefficient _𝑟𝛿_ between predicted and ground-truth perturbation effect vectors **_𝛿_**<sup>^</sup> = **y** ¯pred _−_ **x** ¯ctrl and **_𝛿_** = **y** ¯real _−_ **x** ¯ctrl across all _𝐺_ measured genes. We refer to this metric as Pearson Δ throughout the paper. 

- **DEG Overlap (Overlap** @ _𝑁_ **).** Measures how accurately the model identifies genome-wide biological response drivers by ranking predicted genes by predicted LFC **_𝛿_**<sup>^</sup> = **y** ¯pred _−_ **x** ¯ctrl and selecting top- _𝑁_ candidates ( _𝑁 ∈{_ 50 _,_ 100 _,_ 200 _,_ 500 _}_ , as well as _𝑁_ = _|𝑆_ real _|_ , the number of ground-truth significant DEGs for that perturbation). Comparing predicted top- _𝑁_ sets _𝑆_ pred _,𝑁_ against ground-truth significant DEGs _𝑆_ real (FDR _<_ 0 _._ 05 from Wilcoxon rank-sum tests), `cell-eval` computes Jaccard Overlap (Overlap@ _𝑁_ = _|𝑆_ pred _,𝑁 ∩ 𝑆_ real _|/|𝑆_ pred _,𝑁 ∪ 𝑆_ real _|_ ). 

- • **Significant-Gene Recall (Recallsig).** Measures the fraction of ground-truth significant DEGs recovered by the model. Let _𝑆_ real and _𝑆_ pred denote the sets of genes called significant (FDR _<_ 0 _._ 05) in the ground-truth and predicted differential expression tests, respectively; then Recallsig = _|𝑆_ pred _∩ 𝑆_ real _|/|𝑆_ real _|_ . 

- **LFC Correlation (** _𝜌_ **LFC) and Directional Match (** _𝐷_ **match).** Over ground-truth significant DEGs (FDR _<_ 0 _._ 05), `cell-eval` computes the Spearman rank correlation _𝜌_ LFC = SpearmanR( **_𝛿_**<sup>^</sup> sig _,_ **_𝛿_** sig) to assess fine-grained LFC shift fidelity. We refer to this metric as DE Spearman LFC throughout the paper. The directional match fraction _𝐷_ match measures the proportion of significant DEGs where predicted shift sign matches observed sign (sign( _𝛿_<sup>^</sup> _𝑔_ ) = sign( _𝛿𝑔_ )). 

- **DEG Prioritization PR-AUC and ROC-AUC.** Evaluating continuous genome-wide gene ranking capability without threshold dependence, `cell-eval` constructs ground-truth binary indicators _𝑦𝑝,𝑔_ = I(FDRreal _,𝑝,𝑔 <_ 0 _._ 05) and continuous prediction ranking scores _𝑠𝑝,𝑔_ = _−_ log10(max(FDRpred _,𝑝,𝑔,_ 10<sup>_−_10</sup> )), computing PR-AUC and ROC-AUC per perturbation _𝑝_ . 

37 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Aggregate Benchmark Scoring: Normalized Recovery and Benchmark Score.** Because the 32 benchmark settings span assays with different noise ceilings and because existing architectures support different subsets of generalization splits ( _|𝑆𝑚| ∈_ [11 _,_ 32] for model _𝑚_ ), we summarize each evaluation metric using two complementary aggregate scores that decouple per-task modeling fidelity from cross-modality architectural coverage: 

1. **Normalized Recovery (per-task fidelity over applicable splits):** For each evaluation setting _𝑠 ∈ 𝑆𝑚_ where method _𝑚_ is applicable, raw performance _𝑣𝑚,𝑠_ is linearly rescaled between the unperturbed control baseline _𝑣_ ctrl _,𝑠_ (predicting zero perturbation shift, mapped to 0) and the empirical split-half replicate upper bound _𝑣_ upper _,𝑠_ (mapped to 1): 



<!-- Start of picture text -->
1 𝑣𝑚,𝑠 − 𝑣 ctrl ,𝑠<br>NormalizedRecovery( 𝑚 ) = ∑︁ (M.13)<br>|𝑆𝑚| 𝑠∈𝑆𝑚 𝑣 upper ,𝑠 − 𝑣 ctrl ,𝑠<br><!-- End of picture text -->

For lower-is-better distributional distance metrics (MMD and 1-Wasserstein distance), both numerator and denominator are negated equivalently so that 0 still denotes the unperturbed control error and 1 denotes the replicate noise floor. Averaging strictly over _𝑆𝑚_ evaluates modeling quality on a method’s supported domain without penalizing unsupported modalities or holdout regimes. When comparing two models directly, we additionally compute paired Normalized Recovery and pairwise win rates restricted to their shared applicable intersection _𝑆𝑚_ 1 _∩ 𝑆𝑚_ 2. 

2. **Benchmark Score (unified cross-modality coverage):** To quantify end-to-end utility as a general-purpose perturbation model across all _𝑁_ settings = 32 benchmark splits, Benchmark Score averages raw metric values across the complete benchmark suite, assigning 0 to any setting _𝑠/∈ 𝑆𝑚_ where a model cannot generate predictions: 



<!-- Start of picture text -->
1<br>BenchmarkScore( 𝑚 ) = ∑︁ 𝑣𝑚,𝑠 (M.14)<br>𝑁 settings 𝑠∈𝑆𝑚<br><!-- End of picture text -->

Benchmark Score thus explicitly reflects unified cross-modality coverage alongside prediction accuracy. On bounded classification metrics with a non-zero random-guessing baseline (such as ROC-AUC, where chance expectation is 0 _._ 50), assigning 0 to unsupported settings penalizes missing coverage more severely than random guessing; for such metrics, unpenalized Normalized Recovery (Equation (M.13)) and shared-split comparisons provide the primary measure of per-setting discrimination quality. 

#### **M.3.4. Data Scaling Ablation Protocol** 

To decouple data volume (depth) from biological coverage (breadth), we fine-tuned CellGemma across three subsampling regimes at fractions _𝑓 ∈{_ 5% _,_ 10% _,_ 25% _}_ against the shared 100% baseline (Section 2.3). All runs used single-epoch training with matched hyperparameters (16,384-token packing, batch size 256, cosine decay from 5 _×_ 10<sup>_−_4</sup> to 5 _×_ 10<sup>_−_5</sup> ) and matched compute per fraction (700, 1 _,_ 300, 3 _,_ 300, and 13 _,_ 000 steps at 5%, 10%, 25%, and 100%, spanning 6 _._ 9 _×_ 10<sup>19</sup> to 1 _._ 3 _×_ 10<sup>21</sup> FLOPs). Subsampled datasets were generated across three filtering modes: 

1. **Random subsample (depth scaling):** Individual cells are subsampled uniformly at random with probability _𝑓_ , reducing the number of observed cells per condition while preserving all perturbations and cellular contexts. 

2. **Perturbation subsample (perturbation breadth):** A fraction _𝑓_ of unique active perturbations is sampled without replacement within each dataset, retaining all cells for selected perturbations alongside unperturbed controls. Datasets with too few perturbations to subsample (Dong PBMC and TISCH2 Cohorts) defaulted to uniform random subsampling. 

38 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

3. **Context subsample (context breadth):** A fraction _𝑓_ of unique cell lines (Tahoe-100M, LINCS L1000, EmeraldBay) or cell types (Parse PBMC, TISCH2) is sampled without replacement, retaining all records from selected contexts. Datasets with too few contexts to subsample (single-line screens such as Nadig/Replogle, VCC, Norman, SciPlex 3, and Dong PBMC) defaulted to uniform random subsampling. 

Crucially, test-time evaluation prompts, including empirical conditioning shifts **Δ**<sup>¯</sup> , were held strictly identical across all subsampling fractions and regimes, ensuring that observed scaling differences reflect representations learned by the model weights rather than disparities in prompt conditioning. 

### **M.4. Experimental Validation** 

#### **M.4.1. GPNMB Virtual Screening & CAR T Assays** 

We performed _in silico_ genetic and chemical screens across the three GPNMB-low/negative human thyroid carcinoma cell lines (B-CPAP, IHH-4, and TPC-1), simulating single-gene knockdowns of all 19,880 protein-coding genes and treatments across 15,000 small molecules ( _𝑀_ = 10 repeats per perturbation at _𝑇_ = 0 _._ 7). 

For each perturbation _𝑝_ (gene knockdown or small molecule) in cell line _ℓ_ , we computed the mean _𝜇𝑝,ℓ_ and standard deviation _𝜎𝑝,ℓ_ of predicted GPNMB log-fold change (LFC) across the _𝑀_ = 10 repeats and defined the standardized replicate-consistency _𝑍_ -score: 



<!-- Start of picture text -->
𝜇𝑝,ℓ<br>𝑡𝑝,ℓ = , 𝑍𝑝,ℓ = 𝑡𝑝,ℓ − 𝑡 ¯ ℓ (M.15)<br>max( 𝜎𝑝,ℓ/ √ 𝑀, 𝜖 ) 𝑠𝑡,ℓ<br><!-- End of picture text -->

( _𝜖_ = 10<sup>_−_3</sup> , where _𝑡_<sup>¯</sup> _ℓ_ and _𝑠𝑡,ℓ_ are the mean and standard deviation of _𝑡𝑝,ℓ_ in cell line _ℓ_ ; across lines, we report mean induction LFC and peak replicate _𝑍_ -score). 

We filtered perturbations to retain positive, replicate-consistent GPNMB inducers ( _𝜇𝑝,ℓ >_ 0 _, 𝑍𝑝,ℓ >_ 0), while excluding pan-toxic or cytotoxic compounds in DepMap PRISM/GDSC viability screens, panessential target genes in DepMap CRISPR screens, unexpressed target genes in baseline thyroid RNA-seq profiles, and commercially unavailable molecules. Ranking perturbations within each cell line defines per-line induction ranks _𝑟𝑝,ℓ ∈{_ 1 _,_ 2 _, . . . }_ , which are aggregated across the thyroid panel into each target gene’s best rank ( _𝑟_ KD) and each filtered compound’s worst-line consensus rank ( _𝑟_ Drug). Surviving compounds were mapped to their annotated protein targets and scored for target–drug concordance ( _𝑆_ comb) as the _−_ log10 harmonic mean of their normalized genetic and post-filter compound ranks (higher score = stronger concordance; Supplementary Table A.21), from which five top-ranked leads spanning distinct target classes were selected for wet-lab validation. We used the harmonic mean of normalized ranks as a parameter-free heuristic for combining evidence across dependent screens from the same model, rewarding candidates supported by both screens while still allowing an exceptionally strong hit in one modality to surface when positively supported in the other. 

**Cell culture and reagents** FTC-133 cells were obtained from Sigma-Aldrich. TPC-1, B-CPAP, and IHH-4 cells were obtained from Cytion. All cell lines were transduced to express click beetle green luciferase (CBG) and GFP and sorted to purity. Cells underwent authentication from the Arizona Genetics Core and routine testing for mycoplasma contamination by the Department of Genetics at the University of Pennsylvania (MycoAlert Mycoplasma Detection Kit, Lonza). All tumor cells were cultured in RPMI 1640 (Gibco) supplemented with 10% heat-inactivated fetal bovine serum (FBS, Seradigm), 1% 1 M HEPES buffer solution (Gibco), 1% 100 _×_ GlutaMAX (Gibco), and 1% Penicillin–Streptomycin (Gibco). 

39 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Drug treatments** For _in vitro_ studies, NVP-BHG712 (Cat# HY-13258A), DMH-1 (Cat# HY12273), marimastat (Cat# HY-12169), tesaglitazar (Cat# HY-17444), and TGX-221 (Cat# HY10114) were purchased from MedChemExpress (MCE) and dissolved in DMSO. Complete RPMI-1640 medium was used for further dilution into the indicated concentrations (Table M.5). TPC-1, IHH-4, and B-CPAP thyroid carcinoma cells were treated with the indicated concentrations of NVP-BHG712, marimastat, DMH-1, tesaglitazar, or TGX-221, or with DMSO vehicle control (Table M.5). For flow cytometry experiments, cells were seeded at 1 _×_ 10<sup>5</sup> cells per well in 12-well plates and allowed to adhere overnight before compound addition. Following 48 h of treatment, cells were harvested for non-permeabilized flow cytometric analysis of cell-surface GPNMB expression, as described below. 

For cytotoxicity assays, GFP-expressing tumor cells were seeded at 5 _×_ 10<sup>3</sup> cells per well in 96-well plates and allowed to adhere overnight before treatment with NVP-BHG712, marimastat, DMH-1, or DMSO vehicle control. After 48 h of treatment, the drug-containing medium was removed, and fresh medium containing untransduced control T cells or GPNMB CAR T cells was added. No additional compounds were added during T-cell co-culture. 

**Surface antigen by flow cytometry** Surface expression of GPNMB was assessed under nonpermeabilizing conditions. Cells were washed and stained in 1 _×_ Dulbecco’s phosphate-buffered saline containing 5% heat-inactivated fetal bovine serum. Cells were incubated with a custom rabbit anti-human GPNMB antibody made using the VH and VL sequences from CR011, followed by AF750-conjugated donkey anti-rabbit IgG secondary antibody (Invitrogen, A21039; 1:200). Samples were acquired using a BD FACSymphony A5 SE Cell Analyzer with FACSDiva software (BD Biosciences). 

**GPNMB CAR T cell design and construction** As previously reported [7], VL and VH sequences of CR011, a fully human GPNMB antibody (WO2010135547A1), were combined with a (G4S)3 linker and inserted into a CAR framework containing a Kozak sequence, CD8 _𝛼_ leader, CD8 _𝛼_ hinge and transmembrane domains, 4-1BB and CD3 _𝜁_ endodomains, and cloned into pTRPE, a third-generation self-inactivating lentiviral vector [28]. 

**Lentiviral vector production** HEK293T cells were transfected with lentiviral CAR and packaging plasmids using Lipofectamine 3000 (Invitrogen) following the manufacturer’s protocol. Lentiviral supernatants were collected at 24 h post-transfection and concentrated using high-speed ultracentrifugation. To generate the lentiviral stocks, the resulting concentrated lentivirus batches were resuspended in cold R10 medium (complete RPMI-1640 supplemented with 10% FBS) and stored at _−_ 80<sup>_∘_</sup> C. 

**Primary human CAR T-cell expansion and transduction** Primary human CD4<sup>+</sup> and CD8<sup>+</sup> T cells from de-identified healthy adult volunteer donors were obtained from the University of Pennsylvania Human Immunology Core. CAR T cells were generated as previously described [7]. Briefly, CD4<sup>+</sup> and CD8<sup>+</sup> T cells were combined at a 1:1 ratio, adjusted to 1 _×_ 10<sup>6</sup> cells/mL, and activated using Dynabeads CD3/CD28 CTS (Thermo Fisher Scientific) at a 3:1 bead-to-cell ratio. Approximately 24 h after activation, cells were transduced with the lentiviral vector. Untransduced control T cells underwent the same activation and expansion procedures without exposure to lentiviral vector. 

Activation beads were removed on day 5. Cultures were maintained at approximately 1 _×_ 10<sup>6</sup> cells/mL, and cell number and size were monitored daily using a Multisizer 4 Coulter Counter (Beckman Coulter). T cells were cryopreserved after returning to a resting state, as determined by cell size. Cryopreserved T cells were thawed and used the following day for functional experiments. Healthy human donors ND578 and ND675 were used in this study. 

40 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table M.5** _|_ **Compound concentrations (** _𝜇_ **M) evaluated for surface GPNMB induction across B-CPAP, IHH-4, and TPC-1 human thyroid carcinoma cell lines.** 

|**Compound**|**Concentration (**_𝜇_**M)**|
|---|---|
|NVP-BHG712|0.31, 0.63, 1.25, 2.5, 5|
|Marimastat|20, 50|
|DMH-1|1, 5, 10, 20|
|Tesaglitazar|100|
|TGX-221|2|



**Live-cell imaging cytotoxicity assay** GFP-expressing TPC-1, IHH-4, and B-CPAP cells were seeded overnight and then treated with small molecules as described above. Following removal of the drug-containing medium, GPNMB CAR T cells were added at 2 _×_ 10<sup>4</sup> viable CAR-positive cells per well. Matched untransduced control T cells were added at a number equivalent to the total viable T cell number in the corresponding CAR T cell condition. Phase-contrast and fluorescence images were acquired using an Incucyte SX5 Live-Cell Analysis System (Sartorius). Tumor-cell growth and cytotoxicity were assessed by quantifying GFP-positive area, which was normalized to the baseline value immediately before T cell addition. Each condition was tested in three technical replicate wells, and experiments were performed using CAR T cells and matched untransduced control T cells from two healthy human donors (ND578 and ND675). 

41 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

### **References** 

- [1] J. Abramson, J. Adler, J. Dunger, R. Evans, T. Green, A. Pritzel, O. Ronneberger, L. Willmore, A. J. Ballard, J. Bambrick, et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. _Nature_ , 630(8016):493–500, 2024. 

- [2] A. K. Adduri, D. Gautam, B. Bevilacqua, M. Naghipourfar, A. Imran, R. Shah, N. Teyssier, R. Verma, C. Carpenter, B. Eraslan, et al. Predicting cellular responses to perturbation across diverse contexts with State. _Cell_ , 2026. 

- [3] C. Ahlmann-Eltze, W. Huber, and S. Anders. Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines. _Nature Methods_ , 22(8):1657–1661, 2025. 

- [4] M. Ashburner, C. A. Ball, J. A. Blake, D. Botstein, H. Butler, J. M. Cherry, A. P. Davis, K. Dolinski, S. S. Dwight, J. T. Eppig, et al. Gene ontology: tool for the unification of biology. _Nature genetics_ , 25(1):25–29, 2000. 

- [5] Ž. Avsec, N. Latysheva, J. Cheng, G. Novati, K. R. Taylor, T. Ward, C. Bycroft, L. Nicolaisen, E. Arvaniti, J. Pan, et al. Advancing regulatory variant effect prediction with AlphaGenome. _Nature_ , 649(8099):1206–1218, 2026. 

- [6] W. C. S. K. L. AW. Estimation of clinical trial success rates and related parameters. _Biostatistics_ , 20(2):273–86, 2019. 

- [7] D. J. Baker, L. M. Frommer, U. Uslu, K. K. Patel, D. Zhu, N. W. Engel, J. M. George, W. Zhao, S. I. Kim, L. Sun, et al. AI-driven discovery of GPNMB CAR T cells as a multi-cancer therapy. _Cell_ , 189(13):3871–3882, 2026. 

- [8] I. Bendidi, S. Whitfield, K. Kenyon-Dean, H. B. Yedder, Y. E. Mesbahi, E. Noutahi, and A. K. Denton. Benchmarking transcriptomics foundation models for perturbation analysis: one PCA still rules them all. _arXiv preprint arXiv:2410.13956_ , 2024. 

- [9] G. Brixi, M. G. Durrant, J. Ku, M. Naghipourfar, M. Poli, G. Sun, G. Brockman, D. Chang, A. Fanton, G. A. Gonzalez, et al. Genome modelling and design across all domains of life with Evo 2. _Nature_ , 652(8112):1349–1361, 2026. 

- [10] C. Bunne, S. G. Stark, G. Gut, J. S. Del Castillo, M. Levesque, K.-V. Lehmann, L. Pelkmans, A. Krause, and G. Rätsch. Learning single-cell perturbation responses using neural optimal transport. _Nature methods_ , 20(11):1759–1768, 2023. 

- [11] K. Chi Hao Ly, A. Miraki Feriz, T. Isobe, A. Vahidi, D. Vaghari, A. Rostron, M. Quiroga Londoño, N. Mende, M. Vijayabaskar, M. Moullet, et al. Predicting how perturbations reshape cellular trajectories with PerturbGen. _bioRxiv_ , pages 2026–03, 2026. 

- [12] E. Cole, G.-J. Huizing, S. Addagudi, N. Ho, E. Hasanaj, M. Kuijs, T. Johnstone, M. Carilli, A. Davi, C. Ellington, et al. Foundation models improve perturbation response prediction. _BioRxiv_ , pages 2026–02, 2026. 

- [13] H. Cui, C. Wang, H. Maan, K. Pang, F. Luo, N. Duan, and B. Wang. scGPT: toward building a foundation model for single-cell multi-omics using generative AI. _Nature methods_ , 21(8): 1470–1480, 2024. 

- [14] A. Dixit, O. Parnas, B. Li, J. Chen, C. P. Fulco, L. Jerby-Arnon, N. D. Marjanovic, D. Dionne, T. Burks, R. Raychowdhury, et al. Perturb-Seq: dissecting molecular circuits with scalable single-cell RNA profiling of pooled genetic screens. _cell_ , 167(7):1853–1866, 2016. 

- [15] M. Dong, B. Wang, J. Wei, A. H. de O. Fonseca, C. J. Perry, A. Frey, F. Ouerghi, E. F. Foxman, J. J. Ishizuka, R. M. Dhodapkar, et al. Causal identification of single-cell experimental perturbation effects with CINEMA-OT. _Nature methods_ , 20(11):1769–1779, 2023. 

- [16] S. Gandhi, F. Javadi, V. Svensson, U. Khan, M. G. Jones, J. Yu, D. Merico, H. Goodarzi, and 

42 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

   - N. Alidoust. Tahoe-x1: Scaling perturbation-trained single-cell foundation models to 3 billion parameters. _bioRxiv_ , pages 2025–10, 2025. 

- [17] A. R. Haas, R. J. Golden, L. A. Litzky, B. Engels, L. Zhao, F. Xu, J. A. Taraszka, M. Ramones, B. Granda, W.-J. Chang, J. Jadlowsky, K.-M. Shea, A. Runkle, A. Chew, E. Dowd, V. Gonzalez, F. Chen, X. Liu, C. Fang, S. Jiang, M. M. Davis, N. C. Sheppard, Y. Zhao, J. A. Fraietta, S. F. Lacey, G. Plesa, J. J. Melenhorst, K. Mansfield, J. L. Brogdon, R. M. Young, S. M. Albelda, C. H. June, and J. L. Tanyi. Two cases of severe pulmonary toxicity from highly active mesothelin-directed CAR T cells. _Molecular Therapy_ , 31(8):2309–2325, 2023. doi: 10.1016/j.ymthe.2023.06.006. 

- [18] Y. Han, Y. Wang, X. Dong, D. Sun, Z. Liu, J. Yue, H. Wang, T. Li, and C. Wang. TISCH2: expanded datasets and new tools for single-cell transcriptome analyses of the tumor microenvironment. _Nucleic acids research_ , 51(D1):D1425–D1431, 2023. 

- [19] J. Hao, J. N. Ho, J. A. Lewis, K. A. Karim, R. N. Daniels, P. R. Gentry, C. R. Hopkins, C. W. Lindsley, and C. C. Hong. _In Vivo_ Structure–Activity Relationship Study of Dorsomorphin Analogues Identifies Selective VEGF and BMP Inhibitors. _ACS Chemical Biology_ , 5(2):245–253, 2010. doi: 10.1021/cb9002865. 

- [20] M. Hao, J. Gong, X. Zeng, C. Liu, Y. Guo, X. Cheng, T. Wang, J. Ma, X. Zhang, and L. Song. Large-scale foundation model on single-cell transcriptomics. _Nature methods_ , 21(8):1481–1491, 2024. 

- [21] M. Hay, D. W. Thomas, J. L. Craighead, C. Economides, and J. Rosenthal. Clinical development success rates for investigational drugs. _Nature biotechnology_ , 32(1):40–51, 2014. 

- [22] L. Hetzel, S. Boehm, N. Kilbertus, S. Günnemann, F. Theis, et al. Predicting cellular responses to novel drug perturbations at a single-cell resolution. _Advances in Neural Information Processing Systems_ , 35:26711–26722, 2022. 

- [23] K. Hinohara, H.-J. Wu, S. Vigneau, T. O. McDonald, K. J. Igarashi, K. N. Yamamoto, T. Madsen, A. Fassl, S. B. Egri, M. Papanastasiou, et al. KDM5 histone demethylase activity links cellular transcriptomic heterogeneity to therapeutic resistance. _Cancer cell_ , 34(6):939–953, 2018. 

- [24] A.-M. Istrate, F. Milletari, F. Castrotorres, J. M. Tomczak, M. Torkar, D. Li, and T. Karaletsos. rbio1-training scientific reasoning LLMs with biological world models as soft verifiers. _bioRxiv_ , pages 2025–08, 2025. 

- [25] J. Jumper, R. Evans, A. Pritzel, T. Green, M. Figurnov, O. Ronneberger, K. Tunyasuvunakool, R. Bates, A. Žídek, A. Potapenko, et al. Highly accurate protein structure prediction with AlphaFold. _nature_ , 596(7873):583–589, 2021. 

- [26] K. Z. Kedzierska, L. Crawford, A. P. Amini, and A. X. Lu. Zero-shot evaluation reveals limitations of single-cell foundation models. _Genome Biology_ , 26(1):101, 2025. 

- [27] T. Kudo and J. Richardson. SentencePiece: A simple and language independent subword tokenizer and detokenizer for neural text processing. In _Proceedings of the 2018 conference on empirical methods in natural language processing: System demonstrations_ , pages 66–71, 2018. 

- [28] G. J. Leslie, J. Wang, M. W. Richardson, B. S. Haggarty, K. L. Hua, J. Duong, A. J. Secreto, A. P. O. Jordon, J. Romano, K. E. Kumar, J. J. DeClercq, P. D. Gregory, C. H. June, M. J. Root, J. L. Riley, M. C. Holmes, and J. A. Hoxie. Potent and Broad Inhibition of HIV-1 by a Peptide from the gp41 Heptad Repeat-2 Domain Conjugated to the CXCR4 Amino Terminus. _PLOS Pathogens_ , 12(11):e1005983, 2016. doi: 10.1371/journal.ppat.1005983. 

- [29] D. Levine, S. A. Rizvi, S. Lévy, N. Pallikkavaliyaveetil, D. Zhang, X. Chen, S. Ghadermarzi, R. Wu, Z. Zheng, I. Vrkic, et al. Cell2Sentence: teaching large language models the language of biology. _BioRxiv_ , pages 2023–09, 2024. 

- [30] H. Liang and R. Singh. COMPASS: Component-wise inference of shared and gene-specific 

43 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

perturbation response. _bioRxiv_ , pages 2026–08, 2026. 

- [31] Z. Lin, H. Akin, R. Rao, B. Hie, Z. Zhu, W. Lu, N. Smetanin, R. Verkuil, O. Kabeli, Y. Shmueli, et al. Evolutionary-scale prediction of atomic-level protein structure with a language model. _Science_ , 379(6637):1123–1130, 2023. 

- [32] M. Lotfollahi, F. A. Wolf, and F. J. Theis. scGen predicts single-cell perturbation responses. _Nature methods_ , 16(8):715–721, 2019. 

- [33] M. Lotfollahi, A. K. Susmelj, C. De Donno, Y. Ji, I. L. Ibarra, F. A. Wolf, N. Yakubova, F. J. Theis, and D. Lopez-Paz. Compositional perturbation autoencoder for single-cell response modeling. _BioRxiv_ , 2021. 

- [34] H. E. Miller, G. M. Mejia, F. J. Leblanc, B. Wang, B. Swain, and L. P. d. L. Camillo. Deep learning-based genetic perturbation models do outperform uninformative baselines on wellcalibrated metrics. _bioRxiv_ , pages 2025–10, 2025. 

- [35] A. Nadig, J. M. Replogle, A. N. Pogson, M. Murthy, S. A. McCarroll, J. S. Weissman, E. B. Robinson, and L. J. O’Connor. Transcriptome-wide analysis of differential expression in perturbation atlases. _Nature Genetics_ , 57(5):1228–1237, 2025. 

- [36] T. M. Norman, M. A. Horlbeck, J. M. Replogle, A. Y. Ge, A. Xu, M. Jost, L. A. Gilbert, and J. S. Weissman. Exploring genetic interaction manifolds constructed from rich single-cell phenotypes. _Science_ , 365(6455):786–793, 2019. 

- [37] L. Oesinghaus, S. Becker, L. Vornholz, E. Papalexi, J. Pangallo, A. A. Moinfar, J. Liu, A. La Fleur, M. Shulman, S. Marrujo, et al. A single-cell cytokine dictionary of human peripheral blood. _BioRXiv_ , 2025. 

- [38] C. C. S. Program, S. Abdulla, B. Aevermann, P. Assis, S. Badajoz, S. M. Bell, E. Bezzi, B. Cakir, J. Chaffer, S. Chambers, et al. CZ CELLxGENE Discover: a single-cell data platform for scalable exploration, analysis and modeling of aggregated data. _Nucleic acids research_ , 53(D1): D886–D900, 2025. 

- [39] V. M. Rao, S. Zhang, B. S. Plosky, P. D. Hsu, B. Wang, J. Zou, M. Zitnik, E. J. Topol, and P. Rajpurkar. Generalist biological artificial intelligence in modeling the language of life. _Nature Biotechnology_ , 44(6):918–933, 2026. 

- [40] A. Regev, S. A. Teichmann, E. S. Lander, I. Amit, C. Benoist, E. Birney, B. Bodenmiller, P. Campbell, P. Carninci, M. Clatworthy, et al. The Human Cell Atlas. _elife_ , 6:e27041, 2017. 

- [41] J. M. Replogle, R. A. Saunders, A. N. Pogson, J. A. Hussmann, A. Lenail, A. Guna, L. Mascibroda, E. J. Wagner, K. Adelman, G. Lithwick-Yanai, et al. Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq. _Cell_ , 185(14):2559–2575, 2022. 

- [42] S. A. Rizvi, D. Levine, A. Patel, S. Zhang, E. Wang, C. J. Perry, I. Vrkic, N. M. Constante, Z. Fu, S. He, et al. Scaling large language models for next-generation single-cell analysis. _BioRxiv_ , pages 2025–04, 2026. 

- [43] Y. Roohani, K. Huang, and J. Leskovec. Predicting transcriptional outcomes of novel multigene perturbations with GEARS. _Nature biotechnology_ , 42(6):927–935, 2024. 

- [44] Y. H. Roohani, T. J. Hua, P.-Y. Tung, L. R. Bounds, F. B. Yu, A. Dobin, N. Teyssier, A. Adduri, A. Woodrow, B. S. Plosky, et al. Virtual Cell Challenge: Toward a Turing test for the virtual cell. _Cell_ , 188(13):3370–3374, 2025. 

- [45] A. A. Rose, M. G. Annis, D. T. Frederick, M. Biondini, Z. Dong, L. Kwong, L. Chin, T. Keler, T. Hawthorne, I. R. Watson, et al. MAPK pathway inhibitors sensitize BRAF-mutant melanoma to an antibody-drug conjugate targeting GPNMB. _Clinical Cancer Research_ , 22(24):6088–6098, 2016. 

- [46] A. A. N. Rose, M. G. Annis, Z. Dong, F. Pepin, M. Hallett, M. Park, and P. M. Siegel. ADAM10 Releases a Soluble Form of the GPNMB/Osteoactivin Extracellular Domain with Angiogenic 

44 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

Properties. _PLOS ONE_ , 5(8):e12093, 2010. doi: 10.1371/journal.pone.0012093. 

- [47] N. Savage, S. Grewal, M. V. Shaikh, F. J. Zemp, D. Mckenna, N. Mikolajewicz, H. Najem, J. Pyczek, J. Wei, M. A. Taleb, et al. Dual tumour–myeloid targeting of glioblastoma with GPNMB CAR-T cells. _Nature_ , pages 1–10, 2026. 

- [48] S. Seal, W. Dee, A. Shah, N. Cerisier, A. Zhang, E. Miglietta, K. Titterton, Á. A. Cabrera, D. Boiko, A. Beatson, et al. Counting cells can accurately predict small-molecule bioactivity benchmarks. _Nature Communications_ , 17(1):2436, 2026. 

- [49] R. Sennrich, B. Haddow, and A. Birch. Neural machine translation of rare words with subword units. In _Proceedings of the 54th annual meeting of the association for computational linguistics (volume 1: long papers)_ , pages 1715–1725, 2016. 

- [50] S. M. Shaffer, M. C. Dunagin, S. R. Torborg, E. A. Torre, B. Emert, C. Krepler, M. Beqiri, K. Sproesser, P. A. Brafford, M. Xiao, et al. Rare cell variability and drug-induced reprogramming as a mode of cancer drug resistance. _Nature_ , 546(7658):431–435, 2017. 

- [51] M. D. Skarlinski, S. Cox, J. M. Laurent, J. D. Braza, M. Hinks, M. J. Hammerling, M. Ponnapati, S. G. Rodriques, and A. D. White. Language agents achieve superhuman synthesis of scientific knowledge. _arXiv preprint arXiv:2409.13740_ , 2024. 

- [52] J. W. Squair, M. Gautier, C. Kathe, M. A. Anderson, N. D. James, T. H. Hutson, R. Hudelle, T. Qaiser, K. J. Matson, Q. Barraud, et al. Confronting false discoveries in single-cell differential expression. _Nature communications_ , 12(1):5692, 2021. 

- [53] S. R. Srivatsan, J. L. McFaline-Figueroa, V. Ramani, L. Saunders, J. Cao, J. Packer, H. A. Pliner, D. L. Jackson, R. M. Daza, L. Christiansen, et al. Massively multiplex chemical transcriptomics at single-cell resolution. _Science_ , 367(6473):45–51, 2020. 

- [54] A. Subramanian, R. Narayan, S. M. Corsello, D. D. Peck, T. E. Natoli, X. Lu, J. Gould, J. F. Davis, A. A. Tubelli, J. K. Asiedu, et al. A next generation connectivity map: L1000 platform and the first 1,000,000 profiles. _Cell_ , 171(6):1437–1452, 2017. 

- [55] M. Suda, I. Shimizu, G. Katsuumi, C. L. Hsiao, Y. Yoshida, N. Matsumoto, Y. Yoshida, A. Katayama, J. Wada, M. Seki, et al. Glycoprotein nonmetastatic melanoma protein B regulates lysosomal integrity and lifespan of senescent cells. _Scientific Reports_ , 12(1):6522, 2022. doi: 10.1038/s41598-022-10522-3. 

- [56] D. Sun, W. Gao, H. Hu, and S. Zhou. Why 90% of clinical drug development fails and how to improve it? _Acta Pharmaceutica Sinica B_ , 12(7):3049–3062, 2022. 

- [57] V. Svensson, U. Khan, H. Heydari, A. A. Ubas, N. Thomas, D. Merico, H. Goodarzi, J. Yu, N. Alidoust, and S. Gandhi. Back to basics: Observed statistics are sufficient to predict drug responses. _bioRxiv_ , pages 2026–06, 2026. 

- [58] D. Szklarczyk, R. Kirsch, M. Koutrouli, K. Nastou, F. Mehryary, R. Hachilif, A. L. Gable, T. Fang, N. T. Doncheva, S. Pyysalo, et al. The STRING database in 2023: protein–protein association networks and functional enrichment analyses for any sequenced genome of interest. _Nucleic acids research_ , 51(D1):D638–D646, 2023. 

- [59] G. Team, S. E. Abd, V. Aggarwal, R. Algayres, A. Andreev, O. Bachem, I. Ballantyne, C. Brick, V. Cărbune, M. Casbon, et al. Gemma 4 technical report. _arXiv preprint arXiv:2607.02770_ , 2026. 

- [60] C. V. Theodoris, L. Xiao, A. Chopra, M. D. Chaffin, Z. R. Al Sayed, M. C. Hill, H. Mantineo, E. M. Brydon, Z. Zeng, X. S. Liu, et al. Transfer learning enables predictions in network biology. _Nature_ , 618(7965):616–624, 2023. 

- [61] A. Tröster, S. Heinzlmeir, B.-T. Berger, S. L. Gande, K. Saxena, S. Sreeramulu, V. Linhard, A. H. Nasiri, M. Bolte, S. Müller, B. Kuster, G. Médard, D. Kudlinzki, and H. Schwalbe. NVP-BHG712: Effects of Regioisomers on the Affinity and Selectivity toward the EPHrin 

45 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

Family. _ChemMedChem_ , 13(16):1629–1633, 2018. doi: 10.1002/cmdc.201800398. 

- [62] R. Verma, A. Adduri, B. Bevilacqua, B. Eraslan, D. Burke, H. Goodarzi, and Y. Roohani. PIE: Generalizing perturbation effects across unseen perturbations, contexts and datasets. _bioRxiv_ , pages 2026–10, 2026. 

- [63] C. Wang, M. Karimzadeh, N. G. Ravindra, L. R. Bounds, N. Alerasool, A. C. Huang, S. Ma, D. R. Gulbranson, H. Cui, Y. Lee, et al. X-Cell: Scaling causal perturbation prediction across diverse cellular contexts via diffusion language models. _bioRxiv_ , pages 2026–03, 2026. 

- [64] F. Wenkel, W. Tu, C. Masschelein, H. Shirzad, L. Hodgson, I. Bendidi, C. Eastwood, S. T. Whitfield, C. Russell, Y. El Mesbahi, et al. TxPert: using multiple knowledge graphs for prediction of transcriptomic perturbation effects. _Nature Biotechnology_ , pages 1–8, 2026. 

- [65] M. R. Wu, R. Littman, J. Levine, L. Qiu, T. Biancalani, D. Richmond, and J.-C. Huetter. Contextualizing biological perturbation experiments through language. In _International Conference on Learning Representations_ , volume 2025, pages 73598–73624, 2025. 

- [66] N. D. Youngblut, C. Carpenter, J. Prashar, C. Ricci-Tam, R. Ilango, N. Teyssier, S. Konermann, P. D. Hsu, A. Dobin, D. P. Burke, et al. scBaseCount: an AI agent-curated, uniformly processed, and continually expanding single cell data repository. _bioRxiv_ , pages 2025–02, 2025. 

- [67] F. J. Zemp, Z. Breckenridge, H. Song, G. S. Gill, T. L. Louie, K. Narta, H. Liu, Y. Suh, L. Guignard, E. A. Mandujano-Tinoco, et al. GPNMB-directed CAR T cell therapy against MiT/TFE-family fusion-driven solid tumors. _Nature Cancer_ , pages 1–19, 2026. 

- [68] J. Zhang, A. A. Ubas, R. De Borja, V. Svensson, N. Thomas, N. Thakar, I. Lai, A. Winters, U. Khan, M. G. Jones, et al. Tahoe-100M: A giga-scale single-cell perturbation atlas for context-dependent gene function and cellular modeling. _BioRxiv_ , pages 2025–02, 2025. 

46 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

## **Appendix** 

### **A.1. Supplementary Data Details** 

This section summarizes the training and evaluation data described in Section M.2.1: the TISCH2 Cohorts clinical cohort splits (Table A.1), the composition of the two-stage training corpus (Figure A.1), and the biological and pharmacological diversity of the perturbation corpus (Figure A.2). 

**Table A.1** _|_ **Clinical oncology cohorts, therapy regimens, and benchmark split partitioning in TISCH2 Cohorts.** Overview of the 20 patient tumor microenvironment cohorts derived from TISCH2 [18]. Cohorts are partitioned into 11 training cohorts (evaluated under within-study single-cell holdouts) and 9 held-out test cohorts (evaluated under cross-study zero-shot cohort transfer). Baseline controls are biologically matched pre-treatment biopsies, unperturbed samples, infusion products, or adjacent normal tissue. 

|**Cohort Identifier**|**Cancer Indication**|**Tissue Source**|**Therapy / Perturbation**|**Baseline Control Condition**|
|---|---|---|---|---|
|**_Training Cohorts (_**_𝑁_= 11**_)_**|||||
|`NSCLC_GSE176021_aPD1`|Non-small cell lung cancer|Lung tissue|Neoadjuvant nivolumab (_𝛼_-PD-1)|Normal adjacent lung tissue|
|`BCC_GSE123813_aPD1`|Basal cell carcinoma|Skin tumor|_𝛼_-PD-1 checkpoint blockade|Untreated / pre-treatment tumor|
|`CRC_GSE136394`|Colorectal cancer|TIL / PBMC|TIL adoptive cell therapy|Untreated baseline|
|`MCC_GSE117988_aPD1aCTLA4`|Merkel cell carcinoma|Skin tumor / PBMC|_𝛼_-PD-1 + _𝛼_-CTLA-4|Pre-treatment baseline (`Pre`)|
|`SKCM_GSE115978_aPD1`|Cutaneous melanoma|Skin / Lymph node|_𝛼_-PD-1 / _𝛼_-CTLA-4|Untreated / pre-treatment biopsy|
|`SKCM_GSE159251`|Cutaneous melanoma|Skin tumor / PBMC|_𝛼_-PD-1 + _𝛼_-CTLA-4 / PEG-IL-12|Untreated baseline|
|`SKCM_GSE166181_aPD1`|Cutaneous melanoma|PBMC|Nivolumab / Pembrolizumab|Pre-treatment blood draw (_𝑇_0)|
|`MM_GSE117156`|Multiple myeloma|Bone marrow|Bortezomib (proteasome inhibitor)|Untreated baseline|
|`MM_GSE161801`|Multiple myeloma|Bone marrow tumor|Targeted anti-myeloma drug regimens|Untreated baseline|
|`CLL_GSE111014`|Chronic lymphocytic leukemia|PBMC|Ibrutinib (BTK inhibitor)|Untreated baseline (_𝑑_0)|
|`CLL_GSE125881`|Chronic lymphocytic leukemia|PBMC|CD19-targeted CAR T cell therapy|Infusion product (`IP`)|
|**_Held-Out Test Cohorts (_**_𝑁_|= 9**_)_**||||
|`ALL_GSE153697`|Acute lymphoblastic leukemia|Bone marrow|CD19-targeted CAR T cell therapy|Untreated baseline|
|`Glioma_GSE141383`|Glioblastoma multiforme|Brain tumor|Radiotherapy + temozolomide (RT+TMZ)|Untreated baseline|
|`AML_GSE147989`|Acute myeloid leukemia|PBMC|Cusatuzumab (_𝛼_-CD70 mAb)|Screening baseline (`SCRBL`)|
|`OV_GSE147082`|Ovarian cystadenocarcinoma|Pelvic metastasis|Neoadjuvant platinum/taxane chemo|Chemo-naïve baseline|
|`SCC_GSE123813_aPD1`|Squamous cell carcinoma|Skin tumor|_𝛼_-PD-1 checkpoint blockade|Untreated / pre-treatment tumor|
|`SKCM_GSE120575_aPD1aCTLA4`|Cutaneous melanoma|Metastatic tumor|_𝛼_-PD-1 + _𝛼_-CTLA-4|Untreated / pre-treatment tumor|
|`MM_GSE143317`|Multiple myeloma|Bone marrow|CAR T cell therapy (relapsed patient)|Untreated baseline|
|`MM_GSE164551`|Multiple myeloma|Bone marrow|BCMA-targeted CAR T cell therapy|Pre-infusion baseline|
|`CLL_GSE152469`|Chronic lymphocytic leukemia|Peripheral blood|Ibrutinib (BTK inhibitor)|Untreated baseline (_𝑀_0)|



47 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
Stage 1  Continued pre-training   445.7 M → 245.1 M<br>Stage 2  Perturbation screens      119.4 M → 10.7 M<br>Count<br>10 8<br>10 7<br>10 6<br>10 5<br>CellGemma<br>LINCS L1000<br>2.0 M → 1.1 M<br>Nadig HepG2<br>300 k → 11 k<br>Nadig Jurkat<br>350 k → 14 k<br>EmeraldBay<br>1.8 M → 631 k<br>Cytokine<br>Clinical<br>Tahoe-100M100.6 M → 5.8 M<br>Unperturbedatlases<br>Norman CRISPRa<br>110 k → 21 k<br>Virtual Cell (H1)400 k → 61 k SciPlex 3<br>799 k → 143 k<br>Replogle RPE1750 k → 20 k<br>scBaseCount302.3 M → 101.6 M<br>9.7 M → 2.2 MParse 10M PBMC<br>TISCH2 trial cohorts1.4 M → 699 k<br>Replogle K5621.1 M → 26 k<br>Genetic<br>CZ (CELLxGENE + HCA)143.4 M → 143.4 M<br>104 k → 28 kDong PBMC<br>Chemical<br><!-- End of picture text -->

**Figure A.1** _|_ **Overview and composition of the CellGemma training corpus.** Hierarchical radial representation detailing the multi-stage curation funnel across all training datasets. **Innermost arc** : Training stage demarcation between Stage 1 continued pre-training (CPT, cyan; 445.7 M raw cells yielding 245.1 M emitted examples) and Stage 2 perturbation SFT (gold; 119.4 M raw cells yielding 10.7 M emitted examples). **Middle ring** : High-level data modality groups, spanning unperturbed single-cell atlases, chemical smallmolecule screens, cytokine and immune ligand perturbations, genetic screens, and clinical trial cohorts. **Radial bars** : Training example scale plotted on a radial logarithmic axis (10<sup>5</sup> to 10<sup>8</sup> ). Radial depth represents the input scale of each corpus, with dashed circular reference guides indicating order-of-magnitude decade thresholds. **Outer labels** : Dataset names accompanied by raw single-cell / sequencing read counts and postfiltering emitted training examples (raw _→_ emitted), highlighting curation retention across both large-scale reference atlases (CZ CELLxGENE, HCA, and scBaseCount) and targeted perturbation screens (Tahoe-100M, LINCS L1000, SciPlex 3, EmeraldBay, Parse 10M PBMC, Dong PBMC, Replogle, Nadig, Virtual Cell H1, Norman Combinatorial CRISPRa, and TISCH2 Cohorts). The Nadig & Replogle Perturb-seq dataset is shown as four bars, one per cell line (Replogle K562/RPE1, Nadig HepG2/Jurkat); the 13 perturbation bars therefore correspond to the 10 perturbation datasets. 

48 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
DNA synthesis / repair inhibitor 31 Non-small cell lung (NSCLC)   (1) 817 k<br>Other TK inhibitor 18 Cutaneous melanoma (SKCM)   (4) 127 k<br>Cyclooxygenase inhibitor 13 Multiple myeloma (MM)   (4) 123 k<br>Other MAPK inhibitor 12 Chronic lymphocytic leuk. (CLL)   (3) 104 k<br>EGFR / ERBB inhibitor 12 Basal / squamous cell (BCC, SCC)   (2) 79 k<br>Multi-TK inhibitor 10 Colorectal (CRC)   (1) 67 k<br>Adrenoceptor agonist 8 Glioma   (1) 11 k<br>Microtubule inhibitor 7 Acute leukaemias (ALL, AML)   (2) 10 k<br>mTOR inhibitor 7 Merkel cell carcinoma (MCC)   (1) 10 k<br>JAK / STAT inhibitor 6 Ovarian (OV)   (1) 10 k<br>PI3K / AKT inhibitor 6 10 4 10 5 10 6<br>Single cells (log scale)<br>RAS inhibitor 6<br>Protein synthesis inhibitor 6<br>MEK inhibitor 5 Antibody (checkpoint & targeted mAb) 20<br>Glucocorticoid receptor agonist 5 Cell therapy (CAR-T & TIL) 19<br>CDK inhibitor 5 Small molecule (chemo & targeted) 13<br>Glucose transporter inhibitor 4 0 5 10 15 20<br>Trial arms<br>Retinoic receptor agonist 4<br>HDAC inhibitor 4<br>Androgen receptor antagonist 4 Lung 46<br>GSK3 inhibitor 4 Other / stem cells 36<br>DNA methyltransferase inhibitor 4 Blood / leukaemia 25<br>Hedgehog inhibitor 3 Bowel / colorectal 21<br>RAF inhibitor 3 Skin / melanoma 17<br>Proteasome inhibitor 3 Breast 16<br>0 5 10 Compounds15 20 25 30 35 Ovary 15<br>Brain / CNS 13<br>Uterus 11<br>Chemical  small molecules 14,853 Pancreas 10<br>Genetic  CRISPRi / CRISPRa 941 Liver 9<br>Cytokine  & immune ligands 77 Kidney 9<br>Clinical  therapy arms 34 Prostate 7<br>10 1 10 2 10 3 10 4 0 10 20 30 40 50<br>Unique perturbations (log scale) Cell lines<br>Clinical breadth<br>Chemical breadth<br>Therapy modality<br>Cell-line breadth<br>Perturbation diversity<br><!-- End of picture text -->

**Figure A.2** _|_ **Breadth and multi-modal diversity of the CellGemma perturbation corpus.** Structured overview of the biological and pharmacological diversity across the 10 perturbation datasets comprising Stage 2 training. **Left column, top** : _Chemical breadth_ , showing compound counts across 25 curated MoA classes, led by DNA synthesis/repair inhibitors, tyrosine kinase inhibitors, and cyclooxygenase inhibitors. **Left column, bottom** : _Perturbation diversity_ , illustrating the deduplicated census of 15,905 unique perturbations on a logarithmic scale across chemical small molecules (14,853), genetic guides (941), cytokine and immune ligands (77), and unique clinical therapy regimens (34; identical regimens administered in multiple cohorts are counted once). **Right column, top** : _Clinical breadth_ , displaying single-cell profiles across 10 solid and hematological tumor types spanning the 20 TISCH2 cohorts (logarithmic scale; parenthetical values denote independent trial cohorts per tumor type), led by non-small cell lung cancer ( _>_ 816 k cells), cutaneous melanoma, multiple myeloma, and chronic lymphocytic leukemia. **Right column, middle** : _Therapy modality_ , showing the distribution of the 52 cohort-level TISCH2 clinical trial arms across checkpoint and targeted monoclonal antibodies (20 arms), adoptive cell therapies including CD19/BCMA CAR T and tumor-infiltrating lymphocytes (TILs) (19 arms), and chemotherapeutic/targeted small molecules (13 arms). **Right column, bottom** : _Cell-line breadth_ , showing tissue lineage representation across the complete census of 235 cell lines (234 immortalized human lines plus H1 human embryonic stem cells), led among annotated lineages by lung (46 lines), hematological/leukemia (25 lines), and colorectal (21 lines); a further 36 lines fall into heterogeneous other or stem-cell categories. Horizontal bar thicknesses and data axis widths are standardized across subplots. 

### **A.2. Supplementary Model & Evaluation Reference** 

This section collects reference material for the Methods: token length distributions with gene-native tokenization (Figure A.3; Section M.1.1), expression reconstruction decoder performance on held-out perturbations (Figure A.4; Section M.1.3), dataset-specific QC rationales (Table A.2; Section M.2.2), and the inference cost per cell of each method (Table A.3; Section A.3.1). 

49 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
Input Output<br>Base Tokenizer<br>Gene-Native Tokenization<br>500<br>800<br>400<br>600<br>300<br>400<br>200<br>200<br>100<br>0 0<br>0 2000 4000 6000 8000 10000 0 2000 4000 6000 8000 10000<br>Token Count Token Count<br>Sample Count Sample Count<br><!-- End of picture text -->

**Figure A.3** _|_ **Token length distributions for input prompts and output targets with base** **_vs._ gene-native tokenization.** Extending the vocabulary with dedicated gene tokens significantly reduces sequence length across both input prompts (left) and target output residual sequences (right). 

50 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
Tahoe SciPlex EmeraldBay L1000<br>16<br>1.751.50 Rr  = 0.93 2 = 0.87 2.5 Rr  = 0.92 2 = 0.84 2.001.75 Rr  = 0.69 2 = 0.43 14 Rr  = 0.82 2 = 0.65<br>12<br>1.25 2.0 1.50 10<br>1.25<br>1.00 1.5 8<br>1.00<br>0.75 1.0 0.75 6<br>0.50 0.50 4<br>0.5<br>0.25 0.25 2<br>0.00 0.0 0.00 0<br>0.0 0.5 1.0 1.5 0.0 0.5 1.0 1.5 2.0 2.5 0.0 0.5 1.0 1.5 2.0 0 5 10 15<br>Ground Truth Expression Ground Truth Expression Ground Truth Expression Ground Truth Expression<br>Parse PBMC Dong TISCH Norman<br>5<br>R 2 = 0.80 R 2 = 0.96 R 2 = 0.65 5 R 2 = 0.93<br>5 r  = 0.90 4 r  = 0.98 4 r  = 0.81 r  = 0.96<br>4<br>4<br>3 3<br>3<br>3<br>2 2<br>2 2<br>1 1 1 1<br>0 0 0 0<br>0 1 2 3 4 5 0 1 2 3 4 0 1 2 3 4 5 0 1 2 3 4 5<br>Ground Truth Expression Ground Truth Expression Ground Truth Expression Ground Truth Expression<br>VCC Replogle K562 Replogle RPE1 Nadig Jurkat<br>5 5<br>5 Rr  = 0.99 2 = 0.97 5 Rr  = 0.96 2 = 0.92 Rr  = 0.96 2 = 0.92 Rr  = 0.96 2 = 0.92<br>4 4<br>4 4<br>3 3 3 3<br>2 2 2 2<br>1 1 1 1<br>0 0 0 0<br>0 1 2 3 4 5 0 1 2 3 4 5 0 1 2 3 4 5 0 1 2 3 4 5<br>Ground Truth Expression Ground Truth Expression Ground Truth Expression Ground Truth Expression<br>Nadig HepG2<br>5 R 2 = 0.87<br>r  = 0.93<br>4<br>3<br>2<br>1<br>0<br>0 1 2 3 4 5<br>Ground Truth Expression<br>Predicted Expression Predicted Expression Predicted Expression Predicted Expression<br>Predicted Expression Predicted Expression Predicted Expression Predicted Expression<br>Predicted Expression Predicted Expression Predicted Expression Predicted Expression<br>Predicted Expression<br><!-- End of picture text -->

**Figure A.4** _|_ **Expression reconstruction decoder performance on held-out unseen perturbations across perturbation datasets.** Ground-truth _vs._ reconstructed gene expression profiles, where the decoder is trained and evaluated directly on ground-truth residual response sequences and original numerical values. Panels display held-out perturbations across small-molecule screens (Tahoe, SciPlex, EmeraldBay, L1000), immune stimulations (Parse PBMC, Dong), clinical tissue patient holdout (TISCH), and genetic screens (Norman, VCC, and Nadig/Replogle screens). Dashed lines indicate identity ( _𝑦_ = _𝑥_ ). 

51 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.2** _|_ **Dataset-specific QC and filtering rationales.** Summary of the methodological rationales for applying DEG filtering or bypassing filtering across primary perturbation datasets in the unified preprocessing framework. 

|**Dataset**|**Filtering Status**|**Methodological QC Rationale**|
|---|---|---|
|Tahoe-100M|Filtered (Score _≥_4_._2)|Massive-scale screening (100M+ cells); high-stringency score<br>filtering removes inert compound exposures and weak responses,<br>retaining high-signal transcriptional phenotypes for generative<br>modeling.|
|EmeraldBay|Unfiltered (Bypassed)|Bypasses differential expression filtering to preserve all single-<br>drug and multi-drug combination treatments across cancer cell<br>lines without discarding multi-compound interaction signatures.|
|SciPlex 3|Unfiltered (Bypassed)|Bypasses differential expression filtering; with a relatively small<br>number of compound-dose combinations, retaining all pertur-<br>bations maximizes chemical diversity and dataset coverage.|
|LINCS L1000|Filtered (_|_LFC_| ≥_2_._0)|Bulk chemical screening; LFC thresholding (_|_LFC_| ≥_2_._0) elimi-<br>nates unperturbed or inert chemical compound exposures across<br>the CMap library.|
|Norman Combinatorial CRISPRa|Unfiltered (Bypassed)|Bypasses differential expression filtering; single and pairwise<br>CRISPRa activations exhibit exceptionally strong epistatic<br>effects with a compact set of unique perturbations. Retaining<br>all pairs maximizes combinatorial diversity.|
|Nadig & Replogle Perturb-seq|Filtered (Score _≥_3_._7)|Genome-wide CRISPRi screen across multiple cell lines (K562,<br>HepG2, Jurkat, RPE1); filtered to isolate clear transcriptional<br>repression phenotypes and exclude non-functional sgRNAs.|
|Virtual Cell Challenge|Unfiltered (Bypassed)|Bypasses<br>differential<br>expression<br>filtering;<br>evaluated<br>on<br>standardized, predefined disjoint gene knockdown subsets<br>(Train/Val/Test) to maintain direct benchmark comparabil-<br>ity.|
|Parse 10M PBMC|Filtered (Score _≥_3_._7)|Combinatorial single-cell cytokine screen; filtered to isolate<br>active immune signaling cascades and exclude non-responsive<br>donor/cell-type stimulation pairs.|
|Dong PBMC|Filtered (Score _≥_3_._0)|Single-cell cytokine stimulation screen; score threshold set to 3_._0<br>and pseudobulk neighborhood adjusted (_𝑘_= 3) to account for<br>lower total cell counts while retaining active immune responses.|
|TISCH2 Cohorts|Filtered (Score _≥_4_._2)|Heterogeneous clinical cancer cohorts; high-stringency score<br>filtering removes noisy baseline patient biopsies and isolates<br>true _in vivo_ immunotherapy response signatures.|



52 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.3** _|_ **Inference cost per cell.** FLOPs required to predict one cell’s response to one perturbation, derived under a uniform convention (one multiply-accumulate = two FLOPs; see text). † Cost depends on the number of measured genes; we report the median across ten datasets (range _≤_ 4 _×_ ). Both autoregressive models are evaluated at 1,000 generated gene slots. 

|Method|Architecture|FLOPs / cell|
|---|---|---|
|Rhaister|Additive linear model|3_._3_×_10<sup>4</sup>|
|TxPert|Graph attention network|9_._8_×_10<sup>6</sup>†|
|MLP|Two-layer feedforward|8_._2_×_10<sup>7</sup>†|
|GEARS|Gene-interaction GNN|6_._1_×_10<sup>8</sup>†|
|STATE-SE 600M|Transformer encoder (600M)|1_._3_×_10<sup>12</sup>|
|**CellGemma**|Autoregressive LM (Gemma 4, 4B)|**9**_._**3**_×_**10**<sup>**12**</sup>|
|Tx1-3B|Transformer encoder (3B)|1_._0_×_10<sup>13</sup>|
|C2S-Scale 27B|Autoregressive LM (Gemma 2, 27B)|5_._5_×_10<sup>13</sup>|



53 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

### **A.3. Supplementary Results** 

This section reports supplementary benchmark results: inference cost versus predictive accuracy (Section A.3.1), architectural ablations (Section A.3.2), distribution-level distance metrics (Section A.3.3), per-setting benchmark scores for every method and metric (Section A.3.4), and candidate compounds evaluated in the GPNMB virtual screening cascade (Section A.3.5). 

#### **A.3.1. Inference Cost** **_vs._ Predictive Accuracy** 

We quantify the inference cost of each method as the FLOPs required to predict a single cell’s response to a single perturbation. FLOPs provide a hardware-independent measure of computational burden; we derive them from each architecture under a uniform convention in which one multiplyaccumulate equals two FLOPs, counting all matrix multiplications, attention products, and graph message-passing operations while excluding non-linearities, normalization, biases, and embedding lookups. 

Five of the eight methods have a fixed cost per cell. For MLP, GEARS, and TxPert, cost depends on the number of measured genes; we evaluate these on all ten benchmark datasets (11,923 to 19,860 genes) and report the median, with the full range given in Table A.3. Graph-propagation costs in GEARS and TxPert are shared across cells and amortized over the evaluation batch. CellGemma and C2S-Scale 27B are autoregressive; both are evaluated at 1,000 generated gene slots, so their cost differs only by network size (9 _._ 34 _×_ 10<sup>9</sup> versus 5 _._ 45 _×_ 10<sup>10</sup> FLOPs per token). 

Figure A.5 plots inference cost on a log scale against predictive accuracy for each evaluation metric. The cost axis spans approximately nine orders of magnitude, yet cost does not predict accuracy: the methods are not ordered by expense in any panel, and several models requiring a million-fold fewer FLOPs achieve comparable scores to the largest ones. C2S-Scale 27B, the most expensive method at roughly six times the cost of CellGemma, does not surpass the mean-shift baseline on biologically consequential metrics such as Pearson Δ. CellGemma is the only method that exceeds the mean-shift baseline in every panel. 

The lower-cost methods exhibit divergent behavior across metric families. On correlation-based scores they perform comparably to much larger models, but on metrics that assess the identity and ranking of DEGs, several fall well below the mean-shift baseline. This indicates that compact models can approximate the overall direction and magnitude of a transcriptional response without correctly identifying which genes are responsible. 

These observations indicate that the performance differences reported for CellGemma do not originate from greater computation at inference. A model six times more expensive performs worse; models a million times cheaper are not uniformly worse. The improvement is better attributed to how the prediction task is formulated and to the breadth of the training data than to inference-time scale. From a practical standpoint, CellGemma is not the most expensive model in the comparison, so its accuracy does not come at a prohibitive computational cost. 

54 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
Pearson  DEG R² (k=20) DE Spearman LFC ROC-AUC<br>100T C2S-Sca l e 27B C2S-Sca l e 27B C2S-Sca l e 27B C2S-Sca l e 27B<br>Tx1-3B Tx1-3B Tx1-3B Tx1-3B<br>10T CellGemma CellGemma CellGemma CellGemma<br>1.0T STATE-SE 600M STATE-SE 600M STATE-SE 600M STATE-SE 600M<br>100G<br>10G<br>1.0G GEARS GEARS GEARS GEARS<br>100M MLP MLP MLP MLP<br>10M TxPert TxPert TxPert TxPert<br>1.0M<br>100K<br>Rhaister Rhaister Rhaister Rhaister<br>10K<br>0.15 0.20 0.25 0.30 0.35 0.40 0.45 0.50 0.4 0.2 0.0 0.2 0.4 0.6 0.2 0.3 0.4 0.5 0.6 0.7 0.2 0.1 0.0 0.1 0.2 0.3 0.4<br>Normalized recovery Normalized recovery Normalized recovery Normalized recovery<br>Below the mean-shift baseline Above the mean-shift baseline Mean shift<br>Figure A.5 | Predictive accuracy is not explained by inference cost. Each panel shows one evaluation<br>metric. Points represent methods, plotted by Normalized Recovery (horizontal) against FLOPs per cell on a log<br>scale (vertical; Table A.3).). The dashed line marks the mean-shift baseline; gray and blue shading distinguish<br>scores below and above it. Left-pointing markers denote values outside the plotted range. CellGemma exceeds<br>the mean-shift baseline in every panel while requiring fewer FLOPs than the two largest models.<br>Random subsample Perturbation subsample Cell-line subsample<br>6 Training data Training data Training data<br>5% 5% 5%<br>5 10% 10% 10%<br>25% 25% 25%<br>100% 100% 100%<br>4<br>3<br>2<br>10 18 10 19 10 20 10 21 10 18 10 19 10 20 10 21 10 18 10 19 10 20 10 21<br>Cumulative training FLOPs Cumulative training FLOPs Cumulative training FLOPs<br>Inference cost  (FLOPs per cell)<br>Training loss<br><!-- End of picture text -->

**Figure A.5** _|_ **Predictive accuracy is not explained by inference cost.** Each panel shows one evaluation metric. Points represent methods, plotted by Normalized Recovery (horizontal) against FLOPs per cell on a log scale (vertical; Table A.3).). The dashed line marks the mean-shift baseline; gray and blue shading distinguish scores below and above it. Left-pointing markers denote values outside the plotted range. CellGemma exceeds the mean-shift baseline in every panel while requiring fewer FLOPs than the two largest models. 

**Figure A.6** _|_ **Training loss against cumulative training compute across data-scaling regimes.** Training loss as a function of cumulative training FLOPs for CellGemma trained on 5%, 10%, 25%, or 100% of the training mixture under random subsampling (left, blue), perturbation subsampling (middle, red), and cell-line subsampling (right, green); the 100% full-data trajectory (black) is shared across all three studies. Runs are single-epoch, so loss is measured on data not yet seen; losses of breadth-restricted runs are evaluated on a narrower data stream and are not directly comparable with the random study (Section 2.3). 

55 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
(a)<br>Chemical Genetic<br>Above every baseline<br>0.6 from 5% of the data 0.4 Rhaister Tahoe 0.75<br>0.4 GEARS<br>0.5 0.45 0.46 0.47 0.49 CellGemma 0.2 0.2 E.Bay<br>Rhaister SciPlex 0.60<br>0.4 Mean shift 0.0 0.0 L1000<br>TxPert<br>STATE-SE 600M Nadig/Repl.<br>0.3 Tx1-3B 0.45<br>GEARS Cytokine Clinical VCC<br>R h a i ster Norman<br>0.2 MLP 0.4 0.4<br>C2S-Scale 27BscGPT C2S - Scale 27B Parse 0.30<br>0.1 0.2 0.2<br>CellGemma, random subsample Dong<br>±1 s.e.m. (bootstrap over settings)<br>Baselines, 100% of the data TISCH<br>0.0 5% 10% 25% 100% 0.0 5% 10% 100% 0.0 5% 10% 100% 5% 10% 25% 100% 0.15<br>Fraction of training data Fraction of training data Fraction of training data<br>(b)<br>Chemical Genetic 0.75<br>0.6 0.4 Rhaister Tahoe<br>0.4 GEARS<br>0.5 0.45 0.49 CellGemma 0.2 0.2 E.Bay 0.60<br>0.42 0.43 Rhaister SciPlex<br>0.4 Mean shift 0.0 0.0 L1000<br>TxPert<br>STATE-SE 600M Nadig/Repl. 0.45<br>0.3 Tx1-3B<br>GEARS Cytokine (Parse) Clinical VCC<br>0.2 MLP 0.30 R h a i ster 0.4 Norman 0.30<br>C2S-Scale 27B Parse<br>scGPT C2S - Scale 27B<br>0.1 0.15 0.2<br>CellGemma, perturbation subsample Dong<br>±1 s.e.m. (bootstrap over settings) 0.15<br>Baselines, 100% of the data TISCH<br>0.0 5% 10% 25% 100% 0.00 5% 10% 100% 0.0 5% 10% 100% 5% 10% 25% 100%<br>Fraction of training data Fraction of training data Fraction of training data<br>(c)<br>Chemical Genetic<br>0.6 0.4 Rhaister Tahoe 0.75<br>0.4 GEARS<br>0.5 0.45 0.46 0.46 0.49 CellGemma 0.2 0.2 E.Bay<br>Rhaister SciPlex 0.60<br>0.4 Mean shift 0.0 0.0 L1000<br>TxPert<br>STATE-SE 600M Nadig/Repl.<br>0.3 Tx1-3B 0.45<br>GEARS Cytokine (Parse) Clinical VCC<br>0.2 MLP 0.30 R h a i ster 0.4 Norman<br>C2S-Scale 27BscGPT C2S - Scale 27B Parse 0.30<br>0.1 0.15 0.2<br>CellGemma, cell-line subsample Dong<br>±1 s.e.m. (bootstrap over settings)<br>Baselines, 100% of the data TISCH<br>0.0 5% 10% 25% 100% 0.00 5% 10% 100% 0.0 5% 10% 100% 5% 10% 25% 100% 0.15<br>Fraction of training data Fraction of training data Fraction of training data<br>Normalized Recovery Normalized Recovery<br>Normalized Recovery Normalized Recovery<br>Normalized Recovery Normalized Recovery<br><!-- End of picture text -->

**Figure A.7** _|_ **Data scaling of CellGemma for each subsampling strategy.** CellGemma trained on 5%, 10%, 25% and 100% of the training mixture, subsampled **(a)** uniformly at random, **(b)** by perturbation (fewer distinct perturbations) and **(c)** by cell line (fewer cellular contexts). The 100% model is shared by all three studies. In each row, the left panel shows Normalized Recovery averaged over all 32 held-out settings, with values labeled; the shaded band is _±_ 1 s.e.m. from bootstrap resampling of settings. Horizontal lines mark every published baseline trained on 100% of the data (the strongest in dark gray) and the mean-shift reference (dashed yellow). The middle panels show the same curve per modality, each with the strongest baseline in that modality (gray) and the mean shift (dashed yellow). The right panel shows Normalized Recovery for every setting (rows, grouped by dataset and modality) at every training fraction (columns). In **(b)** , Dong and TISCH have too few perturbations to subsample and were subsampled uniformly; the cytokine panel therefore shows Parse only, and the clinical curve (TISCH only) is dashed. In **(c)** , Replogle, Nadig, VCC, Norman, SciPlex 3 and Dong have too few cell lines to subsample and were subsampled uniformly; the cytokine panel therefore shows Parse only, and the genetic curve is dashed. The left and right panels include all settings. 

56 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

#### **A.3.2. Architectural Ablations** 

To isolate the architectural factors driving CellGemma’s performance, we ablated three core design choices: (i) residual formulation conditioning, (ii) STRING knowledge-graph (KG) conditioning for genetic and cytokine perturbations, and (iii) the asymmetric loss of the expression reconstruction decoder. 

**Residual formulation conditioning.** To test whether CellGemma’s gains come merely from supplying empirical mean shifts or from the autoregressive model itself, we compared CellGemma against a feedforward baseline given the exact same residual inputs (MLP Residual), a standard non-residual MLP, and TxPert across all 32 benchmark settings (Figure A.8; Tables A.4 and A.5). Providing empirical residual priors more than doubles the feedforward baseline’s Pearson Δ (0 _._ 164 _→_ 0 _._ 352), confirming the utility of the residual formulation. However, CellGemma (0 _._ 426 Pearson Δ; 0 _._ 489 Normalized Recovery) still significantly outperforms MLP Residual (0 _._ 352 Pearson Δ; 0 _._ 404 Normalized Recovery) averaged across all 32 settings on both Pearson Δ and DEG _𝑅_<sup>2</sup> ( _𝑘_ = 20), winning 30 of 32 individual settings on Pearson Δ and showing that the autoregressive backbone captures biological response structure well beyond additive mean shifts. 

**STRING knowledge-graph conditioning.** For genetic and cytokine perturbations, CellGemma includes the target gene’s top 20 interacting protein partners from the public STRING database in the input prompt during both training and inference (Section M.1.1 and Table M.3). When a target gene was never perturbed during training, listing its known protein partners connects the unseen target to interacting genes that were observed in the training data. Removing these interaction sentences (CellGemma without KG) across the 16 genetic and cytokine settings consistently reduces accuracy (Figure A.9; Tables A.6 and A.7), lowering Pearson Δ from 0 _._ 444 to 0 _._ 429 and DEG _𝑅_<sup>2</sup> ( _𝑘_ = 20) Normalized Recovery from 0 _._ 552 to 0 _._ 377. The gains from KG conditioning are concentrated where relational priors matter most: zero-shot unseen single-gene knockdowns across all four Nadig/Replogle cell lines (0 _._ 569 _vs._ 0 _._ 542 in HepG2, 0 _._ 448 _vs._ 0 _._ 379 in Jurkat, 0 _._ 453 _vs._ 0 _._ 372 in K562, and 0 _._ 605 _vs._ 0 _._ 593 in RPE1) and hESC VCC (0 _._ 156 _vs._ 0 _._ 135 on Pearson Δ; 0 _._ 798 _vs._ 0 _._ 782 on DEG _𝑅_<sup>2</sup> ). 

**Expression reconstruction decoder.** To map generated residual gene sequences back to continuous expression profiles, CellGemma uses a lightweight MLP decoder trained with an asymmetric differentially-weighted MSE objective (Section M.1.3) that penalizes overpredicting perturbation effect magnitudes ( _𝛼_ = 50) relative to standard symmetric MSE ( _𝛼_ = 1). Holding the generated token sequences from CellGemma fixed and varying only the reconstruction head across all 32 held-out benchmark settings (Figure A.10; Table A.8), asymmetric weighting ( _𝛼_ = 50) improves reconstruction over symmetric MSE ( _𝛼_ = 1) on 25 of 32 settings, raising overall Pearson Δ Benchmark Score from 0 _._ 406 to 0 _._ 426 and Normalized Recovery from 0 _._ 467 to 0 _._ 489. Gains are largest on whole-transcriptome single-cell screens where sparse differential shifts are otherwise diluted by quiescent background genes, including combinatorial CRISPRa in Norman (0 _._ 628 _→_ 0 _._ 740 on both genes seen; 0 _._ 501 _→_ 0 _._ 550 on both genes unseen), EmeraldBay (0 _._ 161 _→_ 0 _._ 246 on unseen perturbations; 0 _._ 249 _→_ 0 _._ 336 on unseen mechanisms; 0 _._ 404 _→_ 0 _._ 483 on unseen pairs), Tahoe-100M (0 _._ 518 _→_ 0 _._ 561 on unseen perturbations; 0 _._ 715 _→_ 0 _._ 759 on unseen pairs), and Parse 10M PBMC (0 _._ 271 _→_ 0 _._ 295 on unseen pairs; 0 _._ 139 _→_ 0 _._ 156 on unseen perturbations), whereas on reduced-representation L1000 profiles (978 dense landmark transcripts) symmetric MSE is slightly higher (0 _._ 408 _vs._ 0 _._ 375 on unseen pairs). Crucially, even with standard symmetric MSE ( _𝛼_ = 1), CellGemma (0 _._ 406 Benchmark Score; 0 _._ 467 Normalized Recovery) substantially outperforms both the mean-shift reference (0 _._ 285 Benchmark Score; 0 _._ 327 Normalized Recovery) and the strongest generalist neural baseline, TxPert (0 _._ 250 Benchmark Score; 0 _._ 308 Normalized Recovery), confirming that the autoregressive token rankings carry the primary biological signal while asymmetric weighting sharpens continuous 

57 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
DRUG GENETIC CYTOKINE CLINICAL<br>Pearson  Tahoe E.Bay SciPlex L1000 Nadig/Repl. VCC Norman Parse Dong TISCH BENCHMARK SCORE NORMALIZED RECOVERY<br>CellGemma .76 .56 .56 .73 .48 .25 .34 .43 .23 .28 .24 .38 .34 .15 .57 .45 .45 .60 .16 .74 .49 .55 .29 .16 .20 .29 .56 .47 .58 .53 .53 .28 0.426 0.489<br>MLP Residual .67 .42 .45 .55 .31 .08 .22 .25 .19 .22 .18 .33 .31 .14 .54 .37 .37 .59 .11 .76 .45 .53 .22 .12 .14 .25 .50 .38 .49 .49 .29 .31 0.352 0.404<br>TxPert .64 .40 .45 .24 .21 .16 .28 .24 .06 .07 .07 .28 .17 .13 .36 .26 .24 .31 .04 .47 .37 .45 .15 .08 .12 .17 .46 .35 .37 .38 0.250 0.308<br>MLP .48 .35 .37 .21 .14 .08 .19 .21 .05 .05 .05 .11 .10 .06 .18 .15 .11 .22 .01 .17 .14 .18 .11 .08 .09 .11 .38 .27 .31 .31 0.164 0.205<br>Mean Shift .56 .26 .29 .59 .30 .05 .08 .25 .08 .09 .09 .27 .15 .13 .48 .35 .34 .56 .11 .53 .45 .49 .20 .06 .16 .21 .39 .35 .47 .50 .23 .05 0.285 0.327<br>Upper Bound .96 .97 .98 .97 .82 .83 .81 .84 .81 .82 .83 .76 .82 .59 .91 .89 .90 .92 .92 .95 .91 .94 .82 .81 .81 .80 .82 .83 .87 .87 .87 .88 0.861 1.00<br>DEG R² (k=20)<br>CellGemma .96 .85 .67 .89 .89 .83 .85 .86 .86 .86 .85 .61 .57 .36 .91 .96 .95 .92 .80 .93 .91 .93 .88 .84 .91 .95 .86 .80 .90 .90 .65 .22 0.818 0.466<br>MLP Residual .94 .85 .66 .87 .91 .87 .89 .84 .84 .84 .84 .51 .51 .35 .88 .94 .93 .90 .73 .96 .87 .91 .87 .86 .88 .92 .93 .77 .92 .92 .39 .32 0.801 0.414<br>TxPert .91 .84 .65 .25 .71 .80 .83 .60 .60 .64 .64 .32 .24 -.03 .91 .90 .90 .90 .77 .84 .87 .90 .77 .72 .73 .85 .91 .62 .91 .85 0.668 -0.011<br>MLP .89 .86 .67 .38 .50 .62 .49 .46 .65 .66 .69 .32 .33 .16 .79 .88 .76 .83 .40 .47 .51 .61 .70 .72 .68 .73 .82 .65 .82 .74 0.587 -0.492<br>Mean Shift .93 .83 .59 .89 .89 .83 .87 .88 .80 .81 .82 .46 .38 .32 .85 .93 .92 .89 .77 .90 .90 .91 .88 .85 .91 .92 .93 .75 .93 .96 .59 .33 0.794 0.389<br>Upper Bound 1.00 1.00 1.00 1.00 .99 .99 .99 .99 .99 .99 1.00 .95 .96 .97 .99 1.00 1.00 .99 1.00 1.00 1.00 1.00 .99 .99 .99 .99 1.00 .99 1.00 1.00 .93 .97 0.990 1.00<br>Held Out<br>Architecture mismatch<br>Modality mismatch<br>Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Cell Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Cell Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Pert+Cell Unseen Drug Unseen Cell Unseen Gene: HepG2 Unseen Gene: Jurkat Unseen Gene: K562 Unseen Gene: RPE1 Unseen Gene Both Genes Seen One Gene Seen Both Genes Unseen Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type Within-Study Cross-Study<br><!-- End of picture text -->

**Figure A.8** _|_ **Ablation of residual formulation across all 32 benchmark settings.** Setting-level scores, Benchmark Score, and Normalized Recovery comparing CellGemma against MLP Residual (a feedforward model given the same empirical residual statistics **Δ**<sup>¯</sup> cell _,𝑐_ and **Δ**<sup>¯</sup> pert _,𝑝_ ), standard non-residual MLP, and TxPert across all 10 benchmark datasets. 



<!-- Start of picture text -->
GENETIC CYTOKINE<br>Pearson  Nadig/Repl. VCC Norman Parse Dong BENCHMARK SCORE NORMALIZED RECOVERY<br>CellGemma (w/ KG) .57 .45 .45 .60 .16 .74 .49 .55 .29 .16 .20 .29 .56 .47 .58 .53 0.444 0.506<br>CellGemma (wo/ KG) .54 .38 .37 .59 .14 .73 .49 .52 .32 .15 .20 .29 .55 .46 .58 .53 0.429 0.490<br>TxPert .36 .26 .24 .31 .04 .47 .37 .45 .15 .08 .12 .17 .46 .35 .37 .38 0.286 0.330<br>GEARS .39 .22 .25 .42 .05 .45 .38 .47 .05 .04 .06 .05 .23 .16 .16 .27 0.229 0.259<br>Mean Shift .48 .35 .34 .56 .11 .53 .45 .49 .20 .06 .16 .21 .39 .35 .47 .50 0.353 0.401<br>Upper Bound .91 .89 .90 .92 .92 .95 .91 .94 .82 .81 .81 .80 .82 .83 .87 .87 0.874 1.00<br>DEG R² (k=20)<br>CellGemma (w/ KG) .91 .96 .95 .92 .80 .93 .91 .93 .88 .84 .91 .95 .86 .80 .90 .90 0.897 0.552<br>CellGemma (wo/ KG) .86 .93 .93 .89 .78 .88 .90 .93 .79 .80 .84 .88 .89 .72 .90 .88 0.862 0.377<br>TxPert .91 .90 .90 .90 .77 .84 .87 .90 .77 .72 .73 .85 .91 .62 .91 .85 0.833 0.209<br>GEARS .85 .93 .93 .86 .77 .84 .88 .92 .68 .69 .67 .68 .75 .53 .81 .80 0.787 0.043<br>Mean Shift .85 .93 .92 .89 .77 .90 .90 .91 .88 .85 .91 .92 .93 .75 .93 .96 0.888 0.489<br>Upper Bound .99 1.00 1.00 .99 1.00 1.00 1.00 1.00 .99 .99 .99 .99 1.00 .99 1.00 1.00 0.996 1.00<br>Held Out<br>Architecture mismatch<br>Modality mismatch<br>Unseen Gene: HepG2 Unseen Gene: Jurkat Unseen Gene: K562 Unseen Gene: RPE1 Unseen Gene Both Genes Seen One Gene Seen Both Genes Unseen Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type<br><!-- End of picture text -->

**Figure A.9** _|_ **Ablation of STRING knowledge-graph conditioning.** Setting-level scores, Benchmark Score, and Normalized Recovery comparing CellGemma with and without KG conditioning against TxPert and GEARS across the 16 genetic and cytokine benchmark settings. 

single-cell profile reconstruction. 

58 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
DRUG GENETIC CYTOKINE CLINICAL<br>Pearson  Tahoe E.Bay SciPlex L1000 Nadig/Repl. VCC Norman Parse Dong TISCH BENCHMARK SCORE NORMALIZED RECOVERY<br>CellGemma ( =50) .76 .56 .56 .73 .48 .25 .34 .43 .23 .28 .24 .38 .34 .15 .57 .45 .45 .60 .16 .74 .49 .55 .29 .16 .20 .29 .56 .47 .58 .53 .53 .28 0.426 0.489<br>CellGemma ( =1) .72 .52 .52 .70 .40 .16 .25 .43 .23 .27 .23 .41 .35 .15 .56 .44 .45 .59 .15 .63 .46 .50 .27 .14 .20 .28 .56 .47 .58 .53 .54 .27 0.406 0.467<br>TxPert .64 .40 .45 .24 .21 .16 .28 .24 .06 .07 .07 .28 .17 .13 .36 .26 .24 .31 .04 .47 .37 .45 .15 .08 .12 .17 .46 .35 .37 .38 0.250 0.308<br>Mean Shift .56 .26 .29 .59 .30 .05 .08 .25 .08 .09 .09 .27 .15 .13 .48 .35 .34 .56 .11 .53 .45 .49 .20 .06 .16 .21 .39 .35 .47 .50 .23 .05 0.285 0.327<br>Upper Bound .96 .97 .98 .97 .82 .83 .81 .84 .81 .82 .83 .76 .82 .59 .91 .89 .90 .92 .92 .95 .91 .94 .82 .81 .81 .80 .82 .83 .87 .87 .87 .88 0.861 1.00<br>Held Out<br>Architecture mismatch<br>Modality mismatch<br>Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Cell Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Cell Unseen Pert+Cell Unseen Drug Unseen MoA Unseen Pert+Cell Unseen Drug Unseen Cell Unseen Gene: HepG2 Unseen Gene: Jurkat Unseen Gene: K562 Unseen Gene: RPE1 Unseen Gene Both Genes Seen One Gene Seen Both Genes Unseen Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type Unseen Pert+Cell Unseen Pert Unseen Donor Unseen Type Within-Study Cross-Study<br><!-- End of picture text -->

**Figure A.10** _|_ **Ablation of the expression reconstruction decoder objective across all 32 benchmark settings.** Setting-level scores, Benchmark Score, and Normalized Recovery for Pearson Δ, comparing identical generated token sequences from CellGemma decoded with asymmetric weighting ( _𝛼_ = 50) against standard symmetric MSE ( _𝛼_ = 1) and TxPert across all 10 benchmark datasets. 

59 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.4** _|_ **DEG** _𝑅_<sup>2</sup> **(** _𝑘_ = 20 **) across benchmark settings.** Values are means over held-out perturbation and cell line pairs; the smaller number beneath is the standard error of the mean. The best method in each setting is in bold. Superscripts on CellGemma report a one-sided paired Wilcoxon signed-rank test against MLP Residual (*** _𝑝<_ 0 _._ 001; ** _𝑝<_ 0 _._ 01; * _𝑝<_ 0 _._ 05; ns, not significant). Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. 

|**Dataset**|**Split**|**CellGemma**|**MLP Residu**|**al**<br>**MLP**|**TxPert**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|Unseen pert./cell|_._**964**<sup>_***_</sup><br>_±_011|_._940<br>_±_014|_._888<br>_±_021|_._914<br>_±_015|_._930<br>_±_013|_._998<br>_±_000|_._775<br>_±_025|
||Unseen pert.|.<br>_._853<sup>ns</sup>|.<br>_._853|.<br>_._857|.<br>_._843|.<br>_._833|.<br>_._999|.<br>_._754|
|||_±_.026<br><sup>ns</sup>|_±_.023<br>|_±_.018<br>|_±_.021<br>|_±_.025<br>|_±_.000<br>|_±_.044<br>|
|**al**|Unseen mechanism|_._674<br>_±_.066|_._657<br>_±_.070|_._669<br>_±_.069|_._646<br>_±_.071|_._593<br>_±_.080|_._998<br>_±_.000|_._491<br>_±_.079|
|**mic**|Unseen cell line|_._**893**<sup>_***_</sup><br>|_._867<br>|_._383<br>|_._254<br>|_._886<br>|_._998<br>|_._677<br>|
|**e**||_±_.011|_±_.012|_±_.028|_±_.039|_±_.016|_±_.000|_±_.026|
|**Ch**<br>EmeraldBay|Unseen pert./cell|_._892<br>|_._**907**<br>|_._499<br>|_._712<br>|_._893<br>|_._991<br>|_._757<br>|
|||_±_.025|_±_.028|_±_.142|_±_.063|_±_.045|_±_.002|_±_.080|
||Unseen pert.|_._831<br>|_._**868**<br>|_._616<br>|_._798<br>|_._825<br>|_._993<br>|_._808<br>|
||Unseen mechanism|_±_.058<br>_._849<br>|_±_.077<br>_._**894**<br>|_±_.155<br>_._494<br>|_±_.078<br>_._827<br>|_±_.069<br>_._869<br>|_±_.002<br>_._995<br>|_±_.065<br>_._821<br>|
||Unseencellline|_±_.010<br>_._**865**<sup>_***_</sup>|_±_.012<br>_._838|_±_.201<br>_._463|_±_.045<br>_._597|_±_.009<br>_._878|_±_.001<br>_._991|_±_.006<br>_._743|
||<br>|_±_.018|_±_.021|_±_.044|_±_.033|_±_.017|_±_.001|_±_.030|
|SciPlex|Unseen pert./cell|_._**859**<sup>_*_</sup>|_._837|_._648|_._595|_._803|_._993|_._781|
|||_±_.018|_±_.020|_±_.033|_±_.033|_±_.023|_±_.001|_±_.029|
||Unseen pert.|_._859<sup>ns</sup>|_._844|_._658|_._640|_._813|_._994|_._799|
|||_±_.023<br><sup>ns</sup>|_±_.027<br>|_±_.041<br>|_±_.033<br>|_±_.032<br>|_±_.001<br>|_±_.033<br>|
||Unseen mechanism|_._849|_._838|_._689|_._638|_._817|_._995|_._806|
|||_±_.054<br>|_±_.058|_±_.061|_±_.068|_±_.059|_±_.001|_±_.060|
|L1000|Unseen pert./cell|_._**614**<sup>_***_</sup>|_._507|_._316|_._323|_._461|_._953|_._192|
|||_±_.009<br>|_±_.011|_±_.011<br>|_±_.010<br>|_±_.012<br>|_±_.008<br>|_±_.014|
||Unseen pert.|_._**574**<sup>_***_</sup>|_._512|_._327|_._240|_._376|_._957|_._280|
|||_±_.012<br><sup>_***_</sup>|_±_.013<br>|_±_.012<br>|_±_.011<br>|_±_.014<br>|_±_.007<br>|_±_.014<br>|
||Unseen cell line|_._**356**|_._349|_._164|_−._026|_._324|_._970|_._249|
|||_±_.022|_±_.022|_±_.020|_±_.019|_±_.023|_±_.012|_±_.022|
|Nadig/Repl.|HepG2|_._**914**<sup>_***_</sup>|_._881|_._788|_._906|_._847|_._995|_._679|
|||_±_.009<br><sup>_***_</sup>|_±_.011<br>|_±_.019<br>|_±_.008<br>|_±_.014<br>|_±_.001<br>|_±_.028<br>|
|**c**|Jurkat|_._**956**<br>|_._937<br>|_._885<br>|_._897<br>|_._932<br>|_._998<br>|_._897<br>|
|**eti**|K562|_±_.005<br>**948**<sup>_***_</sup>|_±_.005<br>929|_±_.011<br>764|_±_.007<br>904|_±_.006<br>924|_±_.000<br>998|_±_.008<br>895|
|**en**||_._<br>_±_.007|_._<br>_±_.007|_._<br>_±_.020|_._<br>_±_.009|_._<br>_±_.008|_._<br>_±_.000|_._<br>_±_.010|
|**G**|RPE1|_._**920**<sup>_***_</sup>|_._896|_._826|_._899|_._889|_._995|_._669|
|||_±_.008<br>|_±_.009|_±_.012|_±_.006|_±_.010|_±_.001|_±_.022|
|VCC|Unseen gene KD|_._**798**<sup>_***_</sup>|_._725|_._400|_._772|_._771|1_._000|_._763|
|||_±_.021|_±_.024|_±_.038|_±_.022|_±_.022|_±_.000|_±_.023|
|Norman|Both genes seen|_._931<sup>ns</sup>|_._963|_._469|_._838|_._898|_._999|_._770|
|||_±_.016<br>|_±_.009|_±_.059|_±_.026|_±_.017|_±_.000|_±_.031|
||One gene seen|_._**912**<sup>_***_</sup>|_._868|_._509|_._865|_._901|_._998|_._814|
|||_±_.007<br>|_±_.011|_±_.026|_±_.010|_±_.008|_±_.000|_±_.014|
||Both genes unseen|_._**935**<sup>_**_</sup>|_._912|_._608|_._899|_._906|_._997|_._857|
|||_±_.016|_±_.021|_±_.054|_±_.023|_±_.021|_±_.001|_±_.030|
|Parse PBMC|Unseen pert./cell|_._878<sup>ns</sup>|_._867|_._702|_._767|_._884|_._995|_._787|
|||_±_.013|_±_.025|_±_.031|_±_.026|_±_.022|_±_.000|_±_.033|
|**e**|Unseen pert.|_._843<sup>ns</sup>|_._864|_._717|_._720|_._855|_._994|_._838|
|**okin**|Unseen donor|_±_.015<br>_._**915**<sup>_***_</sup>|_±_.018<br>_._883|_±_.022<br>_._678|_±_.024<br>_._729|_±_.020<br>_._908|_±_.000<br>_._995|_±_.023<br>_._825|
|**t**||_±_.012|_±_.019|_±_.024|_±_.025|_±_.014|_±_.000|_±_.029|
|**Cy**|Unseen cell type|_._**951**<sup>_**_</sup>|_._924|_._731|_._850|_._920|_._994|_._822|
|||_±_.005<br>|_±_.014|_±_.018|_±_.010|_±_.014|_±_.000|_±_.027|
|Dong PBMC|Unseen pert./cell|_._862<sup>ns</sup>|_._927|_._815|_._910|_._934|_._996|_._630|
|||_±_.033<br>|_±_.028<br>|_±_.053<br>|_±_.016<br>|_±_.017<br>|_±_.001<br>|_±_.109<br>|
||Unseen pert.|_._800<sup>ns</sup>|_._770|_._649|_._622|_._746|_._993|_._509|
|||_±_.048<br><sup>ns</sup>|_±_.038<br>|_±_.060<br>|_±_.076<br>|_±_.067<br>|_±_.002<br>|_±_.083<br>|
||Unseen donor|_._902|_._923|_._823|_._905|_._928|_._998|_._741|
|||_±_.026|_±_.018|_±_.035|_±_.015|_±_.026|_±_.000|_±_.031|
||Ullt|<sup>ns</sup>|||||||
||nseen ce ype|_._897<br>_±_.018|_._923<br>_±_.008|_._736<br>_±_.026|_._850<br>_±_.029|_._962<br>_±_.005|_._998<br>_±_.000|_._684<br>_±_.060|
|**cal**<br>TISCH2|Within study|_._**648**<sup>_***_</sup><br>|_._392<br>|_·_|–|_._586<br>|_._934<br>|_._345<br>|
|**ni**|Crossstud|_±_.018<br><sup>ns</sup>|_±_.021<br>|||_±_.018<br>|_±_.013<br>|_±_.021<br>|
|**Cli**|y|_._222<br>_±_.036|_._323<br>_±_.037|_·_|–|_._325<br>_±_.029|_._968<br>_±_.008|_._309<br>_±_.030|



60 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.5** _|_ **Pearson** Δ **across benchmark settings.** Values are means over held-out perturbation and cell line pairs; the smaller number beneath is the standard error of the mean. The best method in each setting is in bold. Superscripts on CellGemma report a one-sided paired Wilcoxon signed-rank test against MLP Residual (*** _𝑝<_ 0 _._ 001; ** _𝑝<_ 0 _._ 01; * _𝑝<_ 0 _._ 05; ns, not significant). Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. 

|**Dataset**|**Split**|**CellGemma**|**MLP Residu**|**al**<br>**MLP**|**TxPert**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|Unseen pert./cell|_._**759**<sup>_***_</sup><br>_±_.012|_._673<br>_±_.013|_._476<br>_±_.019|_._639<br>_±_.012|_._564<br>_±_.010|_._957<br>_±_.002|_._013<br>_±_.011|
||Unseen pert.|_._**561**<sup>_***_</sup>|_._421|_._349|_._398|_._265|_._968|_._008|
|||_±_.018<br><sup>_***_</sup>|_±_.020<br>|_±_.020<br>|_±_.023<br>|_±_.013<br>|_±_.001<br>|_±_.013<br>|
|**l**|Unseen mechanism|_._**556**<br>|_._454<br>|_._370<br>|_._454<br>|_._293<br>|_._976<br>|_._004<br>|
|**ica**|Ullli|_±_.014<br>**734**<sup>_***_</sup>|_±_.015<br>545|_±_.014<br>207|_±_.016<br>242|_±_.011<br>594|_±_.001<br>970|_±_.011<br>039|
|**em**|nseen ce ne<br>|_._<br>_±_.011|_._<br>_±_.013|_._<br>_±_.016|_._<br>_±_.015|_._<br>_±_.012|_._<br>_±_.001|_._<br>_±_.010|
|**Ch**<br>EmeraldBay|Unseen pert./cell|_._**483**<sup>_***_</sup><br>|_._314<br>|_._142<br>|_._209<br>|_._300<br>|_._816<br>|_._048<br>|
|||_±_.017|_±_.018|_±_.015|_±_.015|_±_.019|_±_.007|_±_.019|
||Unseen pert.|_._**246**<sup>_***_</sup><br>|_._077<br>|_._080<br>|_._160<br>|_._046<br>|_._833<br>|_._004<br>|
|||_±_.011|_±_.013|_±_.014|_±_.012|_±_.010|_±_.005|_±_.010|
||Unseen mechanism|_._**336**<sup>_***_</sup><br>|_._224<br>|_._194<br>|_._282<br>|_._084<br>|_._812<br>|_−._006<br>|
||Unseencellline|_±_.016<br>_._**433**<sup>_***_</sup>|_±_.019<br>_._248|_±_.019<br>_._212|_±_.018<br>_._237|_±_.013<br>_._252|_±_.007<br>_._843|_±_.011<br>_−._036|
||<br>|_±_.015|_±_.017|_±_.016|_±_.017|_±_.016|_±_.006|_±_.013|
|SciPlex|Unseen pert./cell|_._**229**<sup>_*_</sup>|_._189|_._046|_._062|_._082|_._814|_−._010|
|||_±_.020|_±_.014|_±_.005|_±_.008|_±_.011|_±_.006|_±_.007|
||Unseen pert.|_._**276**<sup>_**_</sup>|_._225|_._054|_._072|_._088|_._818|_._000|
|||_±_.018<br>|_±_.010<br>|_±_.004<br>|_±_.007<br>|_±_.009<br>|_±_.006<br>|_±_.008<br>|
||Unseen mechanism|_._236<sup>ns</sup>|_._185|_._049|_._074|_._091|_._825|_._012|
|||_±_.037|_±_.016|_±_.010|_±_.014|_±_.019|_±_.014|_±_.018|
|L1000|Unseen pert./cell|_._**375**<sup>_***_</sup>|_._333|_._108|_._283|_._267|_._762|_−._062|
|||_±_.008|_±_.008|_±_.003|_±_.008|_±_.006|_±_.009|_±_.006|
||Unseen pert.|_._**337**<sup>_***_</sup>|_._314|_._099|_._167|_._146|_._817|_−._044|
|||_±_.010<br><sup>_***_</sup>|_±_.010<br>|_±_.003<br>|_±_.007<br>|_±_.007<br>|_±_.007<br>|_±_.007<br>|
||Unseen cell line|_._**146**|_._141|_._059|_._126|_._128|_._588|_−._017|
|||_±_.012|_±_.012|_±_.005|_±_.009|_±_.008|_±_.014|_±_.006|
|Nadig/Repl.|HepG2|_._**569**<sup>_***_</sup>|_._542|_._179|_._365|_._481|_._915|_−._109|
|**c**|Jurkat|_±_.013<br>_._**448**<sup>_***_</sup><br>|_±_.013<br>_._372<br>|_±_.004<br>_._151<br>|_±_.009<br>_._260<br>|_±_.010<br>_._348<br>|_±_.003<br>_._894<br>|_±_.011<br>_−._006<br>|
|**ti**||_±_.018|_±_.014|_±_.009|_±_.011|_±_.010|_±_.003|_±_.007|
|**ne**|K562|_._**453**<sup>_***_</sup><br>|_._367<br>|_._111<br>|_._243<br>|_._337<br>|_._902<br>|_−._001<br>|
|**Ge**|RPE1|_±_.016<br>**605**<sup>_***_</sup>|_±_.014<br>592|_±_.009<br>217|_±_.013<br>310|_±_.009<br>557|_±_.004<br>923|_±_.005<br>_−._066|
|||_._<br>_±_.016|_._<br>_±_.016|_._<br>_±_.007|_._<br>_±_.011|_._<br>_±_.011|_._<br>_±_.002|_±_.009|
|VCC|Unseen gene KD|_._**156**<sup>_***_</sup>|_._112|_._007|_._042|_._108|_._923|_−._004|
|||_±_.016|_±_.011|_±_.001|_±_.005|_±_.008|_±_.004|_±_.003|
|Norman|Both genes seen|_._740<sup>ns</sup>|_._761|_._165|_._467|_._529|_._952|_._018|
|||_±_.022<br>|_±_.021|_±_.015|_±_.043|_±_.036|_±_.004|_±_.010<br>|
||One gene seen|_._**493**<sup>_***_</sup>|_._447|_._144|_._371|_._454|_._915|_−._001|
|||_±_.020<br>|_±_.017|_±_.008|_±_.022|_±_.015|_±_.005|_±_.006|
||Both genes unseen|_._**550**<sup>_*_</sup>|_._525|_._176|_._446|_._492|_._937|_._018|
|||_±_.025|_±_.033|_±_.015|_±_.047|_±_.030|_±_.008|_±_.024|
|Parse PBMC|Unseen pert./cell|_._**295**<sup>_***_</sup>|_._216|_._113|_._149|_._201|_._823|_._004|
|||_±_.013|_±_.013|_±_.011|_±_.015|_±_.009|_±_.005|_±_.004|
|**e**|Unseen pert.|_._**156**<sup>_***_</sup>|_._123|_._078|_._081|_._060|_._808|_._001|
|**kin**||_±_.012<br><sup>_***_</sup>|_±_.011<br>|_±_.009<br>|_±_.008<br>|_±_.005<br>|_±_.004<br>|_±_.004<br>|
|**o**|Unseen donor|_._**200**|_._141|_._091|_._120|_._159|_._807|_−._011|
|**t**||_±_.017|_±_.015|_±_.010|_±_.014|_±_.010|_±_.005|_±_.004|
|**Cy**|Unseen cell type|_._**293**<sup>_***_</sup>|_._255|_._107|_._171|_._210|_._802|_._010|
|||_±_.015|_±_.015|_±_.011|_±_.015|_±_.010|_±_.004|_±_.004|
|Dong PBMC|Unseen pert./cell|_._**558**<sup>_*_</sup>|_._499|_._383|_._462|_._391|_._823|_._008|
|||_±_095|_±_115|_±_051|_±_081|_±_080|_±_025|_±_016|
||Unseen pert.|.<br>_._**474**<sup>_**_</sup><br>_±_063|.<br>_._381<br>_±_048|.<br>_._269<br>_±_022|.<br>_._353<br>_±_027|.<br>_._345<br>_±_040|.<br>_._827<br>_±_013|.<br>_._010<br>_±_013|
||Unseen donor|.<br>_._**582**<sup>_**_</sup>|.<br>_._486|.<br>_._315|.<br>_._367|.<br>_._469|.<br>_._866|.<br>_−._009|
|||_±_.048|_±_.054|_±_.023|_±_.034|_±_.039|_±_.010|_±_.006|
||Unseen cell type|_._**529**<sup>_*_</sup>|_._489|_._310|_._378|_._502|_._875|_._010|
|||_±_.058|_±_.059|_±_.027|_±_.032|_±_.043|_±_.012|_±_.008|
|**cal**<br>TISCH2|Within study|_._**530**<sup>_***_</sup><br>|_._292<br>|_·_|–|_._225<br>|_._866<br>|_−._004<br>|
|**ni**|Crossstud|_±_.011<br><sup>ns</sup>|_±_.011<br>|||_±_.007<br>|_±_.002<br>|_±_.003<br>|
|**Cli**|y|_._283<br>_±_.019|_._313<br>_±_.013|_·_|–|_._048<br>_±_.006|_._880<br>_±_.003|_._011<br>_±_.006|



61 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.6** _|_ **DEG** _𝑅_<sup>2</sup> **(** _𝑘_ = 20 **) across benchmark settings.** Values are means over held-out perturbation and cell line pairs; the smaller number beneath is the standard error of the mean. The best method in each setting is in bold. Superscripts on CellGemma (w/ KG) report a one-sided paired Wilcoxon signed-rank test against CellGemma (wo/ KG) (*** _𝑝<_ 0 _._ 001; ** _𝑝<_ 0 _._ 01; * _𝑝<_ 0 _._ 05; ns, not significant). Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. 

||**Dataset**|**Split**|**CellGemma**<br>**(w/ KG)**|**CellGemma**<br>**(wo/ KG)**|**TxPert**|**GEARS**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|
||Nadig/Repl.|HepG2<br>|_._**914**<sup>_***_</sup><br>_±_.009<br>|_._858<br>_±_.016|_._906<br>_±_.008|_._853<br>_±_.014|_._847<br>_±_.014|_._995<br>_±_.001|_._679<br>_±_.028|
|||Jurkat|_._**956**<sup>_***_</sup>|_._933|_._897|_._928|_._932|_._998|_._897|
|**ic**|||_±_.005|_±_.005|_±_.007|_±_.006|_±_.006|_±_.000|_±_.008|
|**net**||K562|_._**948**<sup>_***_</sup><br>_±_.007|_._926<br>_±_.008|_._904<br>_±_.009|_._925<br>_±_.008|_._924<br>_±_.008|_._998<br>_±_.000|_._895<br>_±_.010|
|**Ge**||RPE1|_._**920**<sup>_*_</sup><br>_±_.008|_._888<br>_±_.013|_._899<br>_±_.006|_._860<br>_±_.010|_._889<br>_±_.010|_._995<br>_±_.001|_._669<br>_±_.022|
||VCC|Unseen gene KD|_._**798**<sup>_**_</sup><br>|_._782<br>|_._772<br>|_._770<br>|_._771<br>|1_._000<br>|_._763<br>|
||||_±_.021|_±_.023|_±_.022|_±_.022|_±_.022|_±_.000|_±_.023|
||Norman|Both genes seen<br>|_._931<sup>ns</sup><br>_±_.016|_._880<br>_±_.043|_._838<br>_±_.026|_._843<br>_±_.029|_._898<br>_±_.017|_._999<br>_±_.000|_._770<br>_±_.031|
|||One gene seen|_._**912**<sup>_**_</sup>|_._903|_._865|_._875|_._901|_._998|_._814|
||||_±_.007|_±_.007|_±_.010|_±_.010|_±_.008|_±_.000|_±_.014|
|||Both genes unseen|_._**935**<sup>_*_</sup>|_._926|_._899|_._922|_._906|_._997|_._857|
||||_±_.016|_±_.016|_±_.023|_±_.015|_±_.021|_±_.001|_±_.030|
||Parse PBMC|Unseen pert./cell|_._878<sup>ns</sup><br>_±_.013|_._794<br>_±_.035|_._767<br>_±_.026|_._678<br>_±_.026|_._884<br>_±_.022|_._995<br>_±_.000|_._787<br>_±_.033|
|**e**||Unseen pert.|_._843<sup>ns</sup>|_._797|_._720|_._694|_._855|_._994|_._838|
|**n**|||_±_.015|_±_.023|_±_.024|_±_.018|_±_.020|_±_.000|_±_.023|
|**toki**||Unseen donor|_._**915**<sup>_***_</sup><br>_±_.012|_._842<br>_±_.024|_._729<br>_±_.025|_._665<br>_±_.019|_._908<br>_±_.014|_._995<br>_±_.000|_._825<br>_±_.029|
|**y**||Unseen cell type|_._**951**<sup>_***_</sup>|_._881|_._850|_._680|_._920|_._994|_._822|
|**C**|||_±_.005|_±_.019|_±_.010|_±_.018|_±_.014|_±_.000|_±_.027|
||Dong PBMC|Unseen pert./cell|_._862<sup>ns</sup><br>_±_.033|_._892<br>_±_.040|_._910<br>_±_.016|_._746<br>_±_.061|_._934<br>_±_.017|_._996<br>_±_.001|_._630<br>_±_.109|
|||Unseen pert.|_._800<sup>ns</sup>|_._719|_._622|_._533|_._746|_._993|_._509|
||||_±_.048|_±_.050|_±_.076|_±_.078|_±_.067|_±_.002|_±_.083|
|||Unseen donor<br>|_._902<sup>ns</sup><br>_±_.026|_._895<br>_±_.020|_._905<br>_±_.015|_._814<br>_±_.020|_._928<br>_±_.026|_._998<br>_±_.000|_._741<br>_±_.031|
|||Unseen cell type|_._897<sup>ns</sup>|_._880|_._850|_._797|_._962|_._998|_._684|
||||_±_.018|_±_.019|_±_.029|_±_.033|_±_.005|_±_.000|_±_.060|



62 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.7** _|_ **Pearson** Δ **across benchmark settings.** Values are means over held-out perturbation and cell line pairs; the smaller number beneath is the standard error of the mean. The best method in each setting is in bold. Superscripts on CellGemma (w/ KG) report a one-sided paired Wilcoxon signed-rank test against CellGemma (wo/ KG) (*** _𝑝<_ 0 _._ 001; ** _𝑝<_ 0 _._ 01; * _𝑝<_ 0 _._ 05; ns, not significant). Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. 

||**Dataset**|**Split**|**CellGemma**<br>**(w/ KG)**|**CellGemma**<br>**(wo/ KG)**|**TxPert**|**GEARS**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|
||Nadig/Repl.|HepG2<br>|_._**569**<sup>_***_</sup><br>_±_.013<br>|_._542<br>_±_.014|_._365<br>_±_.009|_._388<br>_±_.010|_._481<br>_±_.010|_._915<br>_±_.003|_−._109<br>_±_.011<br>|
|||Jurkat|_._**448**<sup>_***_</sup>|_._379|_._260|_._225|_._348|_._894|_−._006|
|**ic**|||_±_.018|_±_.015|_±_.011|_±_.009|_±_.010|_±_.003|_±_.007|
|**net**||K562|_._**453**<sup>_***_</sup><br>_±_.016|_._372<br>_±_.017|_._243<br>_±_.013|_._253<br>_±_.012|_._337<br>_±_.009|_._902<br>_±_.004|_−._001<br>_±_.005|
|**Ge**||RPE1|_._**605**<sup>_**_</sup><br>_±_.016|_._593<br>_±_.016|_._310<br>_±_.011|_._420<br>_±_.012|_._557<br>_±_.011|_._923<br>_±_.002|_−._066<br>_±_.009|
||VCC|Unseen gene KD|_._156<sup>ns</sup><br>|_._135<br>|_._042<br>|_._052<br>|_._108<br>|_._923<br>|_−._004<br>|
||||_±_.016|_±_.013|_±_.005|_±_.006|_±_.008|_±_.004|_±_.003|
||Norman|Both genes seen<br>|_._740<sup>ns</sup><br>_±_.022|_._734<br>_±_.021|_._467<br>_±_.043|_._454<br>_±_.037|_._529<br>_±_.036|_._952<br>_±_.004|_._018<br>_±_.010|
|||One gene seen|_._493<sup>ns</sup>|_._492|_._371|_._381|_._454|_._915|_−._001|
||||_±_.020|_±_.019|_±_.022|_±_.019|_±_.015|_±_.005|_±_.006|
|||Both genes unseen|_._550<sup>ns</sup><br>_±_.025|_._524<br>_±_.032|_._446<br>_±_.047|_._471<br>_±_.031|_._492<br>_±_.030|_._937<br>_±_.008|_._018<br>_±_.024|
||Parse PBMC|Unseen pert./cell|_._295<sup>ns</sup><br>_±_.013|_._319<br>_±_.015|_._149<br>_±_.015|_._050<br>_±_.009|_._201<br>_±_.009|_._823<br>_±_.005|_._004<br>_±_.004|
|**e**||Unseen pert.|_._156<sup>ns</sup>|_._152|_._081|_._038|_._060|_._808|_._001|
|**n**|||_±_.012|_±_.015|_±_.008|_±_.007|_±_.005|_±_.004|_±_.004|
|**ki**||Unseen donor|_._200<sup>ns</sup><br>|_._203<br>|_._120<br>|_._063<br>|_._159<br>|_._807<br>|_−._011<br>|
|**to**|||_±_.017|_±_.018|_±_.014|_±_.008|_±_.010|_±_.005|_±_.004|
|**y**||Unseen cell type|_._293<sup>ns</sup>|_._295|_._171|_._054|_._210|_._802|_._010|
|**C**|||_±_.015|_±_.016|_±_.015|_±_.007|_±_.010|_±_.004|_±_.004|
||Dong PBMC|Unseen pert./cell|_._558<sup>ns</sup><br>_±_.095|_._553<br>_±_.087|_._462<br>_±_.081|_._226<br>_±_.048|_._391<br>_±_.080|_._823<br>_±_.025|_._008<br>_±_.016|
|||Unseen pert.|_._474<sup>ns</sup>|_._463|_._353|_._157|_._345|_._827|_._010|
||||_±_.063<br>|_±_.062|_±_.027|_±_.028|_±_.040|_±_.013|_±_.013<br>|
|||Unseen donor<br>|_._582<sup>ns</sup><br>_±_.048|_._582<br>_±_.049|_._367<br>_±_.034|_._155<br>_±_.018|_._469<br>_±_.039|_._866<br>_±_.010|_−._009<br>_±_.006|
|||Unseen cell type|_._529<sup>ns</sup>|_._531|_._378|_._272|_._502|_._875|_._010|
||||_±_.058|_±_.056|_±_.032|_±_.026|_±_.043|_±_.012|_±_.008|



63 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.8** _|_ **Pearson** Δ **across benchmark settings.** Values are means over held-out perturbation and cell line pairs; the smaller number beneath is the standard error of the mean. The best method in each setting is in bold. Superscripts on CellGemma ( _𝛼_ =50) report a one-sided paired Wilcoxon signed-rank test against CellGemma ( _𝛼_ =1) (*** _𝑝<_ 0 _._ 001; ** _𝑝<_ 0 _._ 01; * _𝑝<_ 0 _._ 05; ns, not significant). Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. 

|||**CellGemma**<br>|**CellGemma**<br>|||||
|---|---|---|---|---|---|---|---|
|**Dataset**|**Split**|**(**_𝛼_**=50)**|**(**_𝛼_**=1)**|**TxPert**|_MS_|_UB_|_CC_|
|Tahoe-100M|Unseen pert./cell|_._**759**<sup>_***_</sup>|_._715|_._639|_._564|_._957|_._013|
|||_±_.012|_±_.011|_±_.012|_±_.010|_±_.002|_±_.011|
||Unseen pert.|_._**561**<sup>_***_</sup><br>|_._518<br>|_._398<br>|_._265<br>|_._968<br>|_._008<br>|
|||_±_.018<br>|_±_.017|_±_.023|_±_.013|_±_.001|_±_.013|
|**l**|Unseenmechanism|_._**556**<sup>_***_</sup>|_._516|_._454|_._293|_._976|_._004|
|**a**||_±_014|_±_014|_±_016|_±_011|_±_001|_±_011|
|**ic**|Unseen cell line|.<br>_._**734**<sup>_***_</sup>|.<br>_._702|.<br>_._242|.<br>_._594|.<br>_._970|.<br>_._039|
|**m**||_±_.011|_±_.011|_±_.015|_±_.012|_±_.001|_±_.010|
|**he**<br>EmeraldBay|Unseen pert./cell|_._**483**<sup>_***_</sup>|_._404|_._209|_._300|_._816|_._048|
|**C**||_±_.017|_±_.017|_±_.015|_±_.019|_±_.007|_±_.019|
||Unseen pert.|_._**246**<sup>_***_</sup>|_._161|_._160|_._046|_._833|_._004|
|||_±_.011|_±_.010|_±_.012|_±_.010|_±_.005|_±_.010|
||Unseen mechanism|_._**336**<sup>_***_</sup><br>|_._249<br>|_._282<br>|_._084<br>|_._812<br>|_−._006<br>|
|||_±_.016|_±_.016|_±_.018|_±_.013|_±_.007|_±_.011|
||Unseencellline|433<sup>ns</sup>|430|237|252|843|_−._036|
||<br>|_._<br>_±_.015|_._<br>_±_.012|_._<br>_±_.017|_._<br>_±_.016|_._<br>_±_.006|_±_.013|
|SciPlex|Unseen pert./cell|229<sup>ns</sup>|233|062|082|814|_−_010|
|||_._<br>_±_.020|_._<br>_±_.021|_._<br>_±_.008|_._<br>_±_.011|_._<br>_±_.006|_._<br>_±_.007|
||Unseen pert.|**276**<sup>_*_</sup>|268|072|088|818|000|
|||_._<br>_±_.018<br>|_._<br>_±_.019<br>|_._<br>_±_.007<br>|_._<br>_±_.009<br>|_._<br>_±_.006<br>|_._<br>_±_.008<br>|
||Unseen mechanism|_._236<sup>ns</sup>|_._232|_._074|_._091|_._825|_._012|
|||_±_.037|_±_.041|_±_.014|_±_.019|_±_.014|_±_.018|
|L1000|Unseen pert./cell|_._375<sup>ns</sup><br>_±_008|_._408<br>_±_008|_._283<br>_±_008|_._267<br>_±_006|_._762<br>_±_009|_−._062<br>_±_006|
||Unseen pert.|.<br>_._337<sup>ns</sup>|.<br>_._350|.<br>_._167|.<br>_._146|.<br>_._817|.<br>_−._044|
|||_±_010|_±_010|_±_007|_±_007|_±_007|_±_007|
||Unseen cell line|.<br>_._146<sup>ns</sup>|.<br>_._150|.<br>_._126|.<br>_._128|.<br>_._588|.<br>_−._017|
|||_±_.012|_±_.012|_±_.009|_±_.008|_±_.014|_±_.006|
|Nadig/Repl.|HepG2|_._569<sup>ns</sup>|_._565|_._365|_._481|_._915|_−._109|
|||_±_.013|_±_.013|_±_.009|_±_.010|_±_.003|_±_.011|
|**ic**|Jurkat|_._448<sup>ns</sup><br>|_._444<br>|_._260<br>|_._348<br>|_._894<br>|_−._006<br>|
|**et**|K562|_±_.018<br>453<sup>ns</sup>|_±_.018<br>450|_±_.011<br>243|_±_.010<br>337|_±_.003<br>902|_±_.007<br>_−._001|
|**n**||_._<br>_±_016|_._<br>_±_017|_._<br>_±_013|_._<br>_±_009|_._<br>_±_004|_±_005|
|**Ge**|RPE1|.<br>_._**605**<sup>_***_</sup>|.<br>_._590|.<br>_._310|.<br>_._557|.<br>_._923|.<br>_−._066|
|||_±_.016|_±_.016|_±_.011|_±_.011|_±_.002|_±_.009|
|VCC|Unseen gene KD|_._156<sup>ns</sup>|_._154|_._042|_._108|_._923|_−._004|
|||_±_.016|_±_.016|_±_.005|_±_.008|_±_.004|_±_.003|
|Norman|Both genes seen|_._**740**<sup>_***_</sup><br>|_._628<br>|_._467<br>|_._529<br>|_._952<br>|_._018<br>|
||One gene seen|_±_.022<br>_._**493**<sup>_***_</sup>|_±_.028<br>_._462|_±_.043<br>_._371|_±_.036<br>_._454|_±_.004<br>_._915|_±_.010<br>_−._001|
|||_±_.020|_±_.021|_±_.022|_±_.015|_±_.005|_±_.006|
||Both genes unseen|_._**550**<sup>_**_</sup><br>|_._501<br>|_._446<br>|_._492<br>|_._937<br>|_._018<br>|
|||_±_.025|_±_.021|_±_.047|_±_.030|_±_.008|_±_.024|
|Parse PBMC|Unseen pert./cell|_._**295**<sup>_***_</sup>|_._271|_._149|_._201|_._823|_._004|
|||_±_.013|_±_.012|_±_.015|_±_.009|_±_.005|_±_.004|
|**ne**|Unseen pert.|_._**156**<sup>_***_</sup><br>|_._139<br>|_._081<br>|_._060<br>|_._808<br>|_._001<br>|
|**ki**|Unseendonor|_±_.012<br>200<sup>ns</sup>|_±_.011<br>198|_±_.008<br>120|_±_.005<br>159|_±_.004<br>807|_±_.004<br>_−._011|
|**yto**|<br>|_._<br>_±_.017|_._<br>_±_.017|_._<br>_±_.014|_._<br>_±_.010|_._<br>_±_.005|_±_.004|
|**C**|Unseen cell type|**293**<sup>_***_</sup>|284|171|210|802|010|
|||_._<br>_±_.015|_._<br>_±_.014|_._<br>_±_.015|_._<br>_±_.010|_._<br>_±_.004|_._<br>_±_.004|
|Dong PBMC|Unseen pert./cell|558<sup>ns</sup>|558|462|391|823|008|
|||_._<br>_±_.095|_._<br>_±_.095|_._<br>_±_.081|_._<br>_±_.080|_._<br>_±_.025|_._<br>_±_.016|
||Unseen pert.|474<sup>ns</sup>|474|353|345|827|010|
|||_._<br>_±_063|_._<br>_±_063|_._<br>_±_027|_._<br>_±_040|_._<br>_±_013|_._<br>_±_013|
||Unseen donor|.<br>_._582<sup>ns</sup>|.<br>_._582|.<br>_._367|.<br>_._469|.<br>_._866|.<br>_−._009|
|||_±_.048|_±_.048|_±_.034|_±_.039|_±_.010|_±_.006|
||Unseen cell type|_._529<sup>ns</sup>|_._529|_._378|_._502|_._875|_._010|
|||_±_.058|_±_.058|_±_.032|_±_.043|_±_.012|_±_.008|
|**cal**<br>TISCH2|Within study|_._530<sup>ns</sup><br>|_._543<br>|–|_._225<br>|_._866<br>|_−._004<br>|
|**ni**|Ctd|_±_.011<br><sup>_*_</sup>|_±_.010<br>||_±_.007<br>|_±_.002<br>|_±_.003<br>|
|**Cli**|ross suy|_._**283**<br>_±_.019|_._273<br>_±_.014|–|_._048<br>_±_.006|_._880<br>_±_.003|_._011<br>_±_.006|



64 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

|DEG MMD (k=20)|DRUG|GENETIC|CYTO|KINE|CLINICAL|NORMALIZED RECOVERY|
|---|---|---|---|---|---|---|
||Tahoe<br>E.Bay<br>SciPlex<br>L1000|Nadig/Repl.<br>VCC<br>Norman|Parse|Dong|TISCH||
|CellGemma|.07<br>.21<br>.39<br>.15<br>.09<br>.13<br>.15<br>.13<br>.14<br>.15<br>.20<br>3.89 3.24 5.60|.49<br>.36<br>.33<br>.50<br>.66<br>.30<br>.39<br>.37|.16<br>.17<br>.12<br>.09|.49<br>.29<br>.48<br>.22|.97 1.00|0.352|
|Rhaister|.14<br>.16<br>.08<br>.39<br>.21<br>4.09<br>5.68||.12<br>.13<br>.11|.66<br>.44<br>.20||0.270|
|C2S-Scale 27B|.30<br>.40<br>.56<br>.45<br>.19<br>.19<br>.26<br>.29<br>.37<br>.40<br>.45<br>4.29 3.55 5.76|.86<br>.58<br>.58<br>.83<br>.84<br>.58<br>.63<br>.68|.28<br>.26<br>.26<br>.23|.53<br>.59<br>.70<br>.53|1.11 .92|-0.198|
|STATE-SE 600M|.17<br>.63<br>.10<br>.28<br>.29||.45<br>.43<br>.27|.41<br>.51<br>.36||-0.286|
|Tx1-3B|.15<br>.63<br>.11<br>.34<br>.46||.50<br>.50<br>.41|.43<br>.62<br>.39||-0.570|
|GEARS||.80<br>.55<br>.50<br>.87<br>.84<br>.55<br>.52<br>.49|2.01 2.01 1.87 1.97|.72<br>.69<br>.84<br>.54||-2.798|
|TxPert|1.09 1.24 1.50 1.60<br>1.31 1.18 1.31 1.30<br>1.12 1.16 1.23<br>5.03 4.55 6.58|1.91 2.20 2.07 2.06<br>2.40<br>1.49 1.40 1.35|.96<br>.99<br>.88<br>.92|1.04 1.22 1.12 .98||-3.197|
|MLP|1.10 1.24 1.46 1.70<br>1.24 1.15 1.49 1.27<br>1.17 1.22 1.34<br>5.17 4.62 6.43|2.24 1.69 2.14 2.20<br>3.14<br>2.43 2.46 2.50|2.18 2.17 1.70 1.83|1.72 1.52 1.71 1.72||-4.447|
|scGPT||4.21 4.50 4.59 3.99<br>4.68<br>4.37 4.26 4.46|4.01 3.91 4.04 3.88|4.40 3.71 4.54 4.40||-10.155|
|Mean Shift|.11<br>.24<br>.45<br>.15<br>.09<br>.13<br>.15<br>.13<br>.18<br>.18<br>.22<br>4.08 3.47 5.78|.69<br>.46<br>.42<br>.58<br>.79<br>.40<br>.41<br>.47|.14<br>.15<br>.13<br>.12|.41<br>.41<br>.47<br>.20|1.10 .90|0.281|
|Upper Bound|.01<br>.01<br>.01<br>.01<br>.02<br>.02<br>.02<br>.02<br>.02<br>.02<br>.02<br>2.12 1.57 4.01|.08<br>.04<br>.03<br>.08<br>.01<br>.02<br>.03<br>.04|.03<br>.03<br>.03<br>.03|.06<br>.05<br>.05<br>.02|.29<br>.13|1.00|
|DEG Wasserstein-1 (k=20)|||||||
|CellGemma|1.02 1.25 1.52 1.14<br>1.72 1.85 2.09 1.64<br>1.05 1.12 1.18 18.8918.8423.31|2.63 2.43 2.42 2.53<br>3.33<br>2.87 2.74 2.59|6.07 6.27 5.83 5.86|2.98 2.56 2.55 2.97|6.57 8.66|0.240|
|Rhaister|1.16<br>1.15<br>1.81<br>1.84<br>1.16<br>21.58<br>24.15||6.11<br>6.04 6.20|3.07<br>2.26 2.19||0.237|
|GEARS||2.89 2.61 2.49 2.84<br>3.44<br>3.36 2.93 2.66|6.74 6.46 6.81 6.86|3.21 3.35 3.07 2.96||0.108|
|TxPert|1.20 1.31 1.55 1.81<br>1.81 1.78 2.04 1.82<br>1.30 1.35 1.38 23.7624.2728.24|2.75 3.12 2.90 2.82<br>3.47<br>3.46 3.00 2.80|6.39 6.45 6.54 6.18|2.43 3.07 2.41 2.63||0.012|
|STATE-SE 600M|1.24<br>1.63<br>1.89<br>1.91<br>1.29||8.21<br>7.92 7.40|2.45<br>2.32 2.48||0.002|
|MLP|1.21 1.31 1.52 1.71<br>1.96 1.93 2.44 1.94<br>1.22 1.29 1.35 23.7622.6925.20|3.41 3.01 3.84 3.16<br>5.29<br>5.35 4.98 4.82|6.61 6.35 6.69 6.59|2.91 2.84 2.86 3.29||-0.075|
|Tx1-3B|1.23<br>1.67<br>1.85<br>2.00<br>1.58||8.37<br>8.39 8.06|2.79<br>2.88 2.79||-0.104|
|C2S-Scale 27B|1.57 1.83 1.97 1.93<br>1.99 2.05 2.44 2.14<br>1.45 1.54 1.63 25.5223.8225.56|3.31 2.71 4.23 3.22<br>3.48<br>4.72 4.10 4.11|6.80 6.58 6.78 6.70|3.02 3.56 3.26 3.38|9.14 9.60|-0.147|
|scGPT||9.7111.4012.248.57 12.68 11.7810.7811.41|14.2513.2714.4213.48|10.568.1110.8411.53||-2.623|
|Mean Shift|1.16 1.34 1.63 1.16<br>1.81 1.93 2.13 1.68<br>1.12 1.16 1.20 22.0222.5323.88|2.95 2.56 2.51 2.72<br>3.43<br>3.07 2.77 2.77|6.18 6.12 6.03 6.18|2.35 2.68 2.28 2.18|7.22 8.32|0.191|
|Upper Bound|.37<br>.38<br>.38<br>.36<br>.69<br>.66<br>.72<br>.60<br>.36<br>.36<br>.36<br>13.2110.2323.79|.83<br>.79<br>.74<br>.80<br>.75<br>.88<br>.84<br>.81|2.19 2.20 2.19 2.28|.75<br>.78<br>.71<br>.84|2.06 1.91|1.00|
|Held Out|||||||
||Unseen Pert+Cell<br>Unseen Drug<br>Unseen MoA<br>Unseen Cell<br>Unseen Pert+Cell<br>Unseen Drug<br>Unseen MoA<br>Unseen Cell<br>Unseen Pert+Cell<br>Unseen Drug<br>Unseen MoA<br>Unseen Pert+Cell<br>Unseen Drug<br>Unseen Cell|Unseen Gene: HepG2<br>Unseen Gene: Jurkat<br>Unseen Gene: K562<br>Unseen Gene: RPE1<br>Unseen Gene<br>Both Genes Seen<br>One Gene Seen<br>Both Genes Unseen|Unseen Pert+Cell<br>Unseen Pert<br>Unseen Donor<br>Unseen Type|Unseen Pert+Cell<br>Unseen Pert<br>Unseen Donor<br>Unseen Type|Within-Study<br>Cross-Study|Architecture mismatch<br>Modality mismatch|



**Figure A.11** _|_ **CellGemma’s performance measured by distribution-level distances.** (top) MMD and (bottom) 1-Wasserstein distance between predicted and observed perturbed cells, computed on the top 20 DEGs of each perturbation. Lower is better. Each tile is the mean over held-out perturbation–cell line pairs in one benchmark setting; darker shading marks lower values. Gray tiles, architecture mismatch; hatched tiles, modality mismatch. Right, normalized recovery averaged over the settings each method can be evaluated on (0, unperturbed control; 1, upper bound); the dashed line marks the mean-shift baseline. Per-setting values with s.e.m. are given in Supplementary Tables A.17 to A.20. 

#### **A.3.3. Distribution-Level Distance Metrics** 

We evaluate single-cell distribution alignment using Maximum Mean Discrepancy (MMD) and 1-Wasserstein distance across differentially expressed genes (Figure A.11; Supplementary Tables A.17 to A.20). 

#### **A.3.4. Per-Setting Benchmark Scores** 

The following tables (Tables A.9 to A.20) report per-setting scores for every method on each evaluation metric (Section M.3.3): Pearson Δ (Table A.9), DEG _𝑅_<sup>2</sup> at _𝑘 ∈{_ 10 _,_ 20 _,_ 50 _,_ 100 _}_ (Table A.10), Overlap@ _𝑁_ at _𝑁 ∈{_ 50 _,_ 100 _,_ 200 _,_ 500 _, |𝑆_ real _|}_ (Table A.11), PR-AUC (Table A.12), ROC-AUC (Table A.13), directional match (Table A.14), significant-gene recall (Table A.15), DE Spearman LFC (Table A.16), MMDDEG (Tables A.17 and A.18), and _𝑊_ 1 _,_ DEG (Tables A.19 and A.20). Each value is the mean over held-out perturbation–cell line pairs in one benchmark setting, with its s.e.m. 

65 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.9** _|_ **Pearson** Δ **across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS **|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**759**<sup>***</sup><br>_±_.012|_._639<br>_±_.012|_·_|_·_|_._491<br>_±_.013|_._502<br>_±_.017|_._654<br>_±_.018|_._476<br>_±_.019|_._251<br>_±_.012|_._564<br>_±_.010|_._957<br>_±_.002|_._013<br>_±_.011|
||Unseen pert.|_._**561**<sup>***</sup><br>_±_.018|_._398<br>_±_.023|_·_|_·_|–|–|–|_._349<br>_±_.020|_._210<br>_±_.013|_._265<br>_±_.013|_._968<br>_±_.001|_._008<br>_±_.013|
||Unseen mechanism|_._**556**<sup>***</sup><br>_±_.014|_._454<br>_±_.016|_·_|_·_|–|–|–|_._370<br>_±_.014|_._207<br>_±_.012|_._293<br>_±_.011|_._976<br>_±_.001|_._004<br>_±_.011|
|**cal**|Unseen cell line|_._**734**<sup>***</sup><br>_±_.011|_._242<br>_±_.015|_·_|_·_|_._272<br>_±_.013|_._269<br>_±_.012|_._699<br>_±_.013|_._207<br>_±_.016|_._213<br>_±_.010|_._594<br>_±_.012|_._970<br>_±_.001|_._039<br>_±_.010|
|**mi**<br>EmeraldBay|Unseen pert./cell|_._**483**<sup>***</sup><br>|_._209<br>|_·_|_·_|_._228<br>|_._227<br>|_._312<br>|_._142<br>|_._112<br>|_._300<br>|_._816<br>|_._048<br>|
|**e**||_±_.017|_±_.015|||_±_.012|_±_.013|_±_.021|_±_.015|_±_.009|_±_.019|_±_.007|_±_.019|
|**Ch**|Unseen pert.|_._**246**<sup>***</sup><br>_±_.011|_._160<br>_±_.012|_·_|_·_|–|–|–|_._080<br>_±_.014|_._078<br>_±_.007|_._046<br>_±_.010|_._833<br>_±_.005|_._004<br>_±_.010|
||Unseen mechanism|_._**336**<sup>**</sup><br>_±_.016|_._282<br>_±_.018|_·_|_·_|–|–|–|_._194<br>_±_.019|_._093<br>_±_.009|_._084<br>_±_.013|_._812<br>_±_.007|_−._006<br>_±_.011|
||Unseen cell line|_._**433**<sup>***</sup><br>_±_.015|_._237<br>_±_.017|_·_|_·_|_._231<br>_±_.012|_._241<br>_±_.012|_._253<br>_±_.021|_._212<br>_±_.016|_._132<br>_±_.009|_._252<br>_±_.016|_._843<br>_±_.006|_−._036<br>_±_.013|
|SciPlex|Unseen pert./cell|_._**229**<sup>***</sup><br>_±_.020|_._062<br>_±_.008|_·_|_·_|_._053<br>_±_.008|_._069<br>_±_.009|_._017<br>_±_.011|_._046<br>_±_.005|_._021<br>_±_.007|_._082<br>_±_.011|_._814<br>_±_.006|_−._010<br>_±_.007|
||Unseen pert.|**276**<sup>***</sup>|072|_·_|_·_|–|–|–|054|010|088|818|000|
|||_._<br>_±_.018|_._<br>_±_.007||||||_._<br>_±_.004|_._<br>_±_.007|_._<br>_±_.009|_._<br>_±_.006|_._<br>_±_.008|
||Unseen mechanism|_._**236**<sup>***</sup><br>_±_.037|_._074<br>_±_.014|_·_|_·_|–|–|–|_._049<br>_±_.010|_−._017<br>_±_.013|_._091<br>_±_.019|_._825<br>_±_.014|_._012<br>_±_.018|
|L1000|Unseen pert./cell|_._375<sup>ns</sup><br>_±_.008|_._283<br>_±_.008|_·_|_·_|_·_|_·_|_._**392**<br>_±_.009|_._108<br>_±_.003|_._052<br>_±_.007|_._267<br>_±_.006|_._762<br>_±_.009|_−._062<br>_±_.006|
||Unseen pert.|_._**337**<sup>***</sup>|_._167|_·_|_·_|–|–|–|_._099|_._054|_._146|_._817|_−._044|
|||_±_.010|_±_.007||||||_±_.003|_±_.008|_±_.007|_±_.007|_±_.007|
||Unseen cell line|_._**146**<sup>***</sup><br>_±_.012|_._126<br>_±_.009|_·_|_·_|_·_|_·_|_._135<br>_±_.012|_._059<br>_±_.005|_._020<br>_±_.009|_._128<br>_±_.008|_._588<br>_±_.014|_−._017<br>_±_.006|
|Nadig/Repl.|HepG2|_._**569**<sup>***</sup><br>_±_.013<br>|_._365<br>_±_.009|_._388<br>_±_.010|_._099<br>_±_.008|–|–|–|_._179<br>_±_.004|_._177<br>_±_.015|_._481<br>_±_.010|_._915<br>_±_.003|_−._109<br>_±_.011|
||Jurkat|_._**448**<sup>***</sup><br>_±_.018|_._260<br>_±_.011|_._225<br>_±_.009|_._163<br>_±_.011|–|–|–|_._151<br>_±_.009|_._100<br>_±_.019|_._348<br>_±_.010|_._894<br>_±_.003|_−._006<br>_±_.007|
|**tic**|K562|_._**453**<sup>***</sup>|_._243|_._253|_._127|–|–|–|_._111|_._113|_._337|_._902|_−._001|
|**ne**||_±_.016|_±_.013|_±_.012|_±_.013||||_±_.009|_±_.012|_±_.009|_±_.004|_±_.005|
|**Ge**|RPE1|_._**605**<sup>***</sup>|_._310|_._420|_._120|–|–|–|_._217|_._169|_._557|_._923|_−._066|
|||_±_.016|_±_.011|_±_.012|_±_.006||||_±_.007|_±_.012|_±_.011|_±_.002|_±_.009|
|VCC|Unseen gene KD|_._**156**<sup>***</sup><br>_±_.016|_._042<br>_±_.005|_._052<br>_±_.006|_._032<br>_±_.004|–|–|–|_._007<br>_±_.001|_−._004<br>_±_.003|_._108<br>_±_.008|_._923<br>_±_.004|_−._004<br>_±_.003|
|Norman|Both genes seen|_._**740**<sup>***</sup><br>_±_.022|_._467<br>_±_.043|_._454<br>_±_.037|_._192<br>_±_.020|–|–|–|_._165<br>_±_.015|_._101<br>_±_.013|_._529<br>_±_.036|_._952<br>_±_.004|_._018<br>_±_.010|
||One gene seen|_._**493**<sup>***</sup>|_._371|_._381|_._185|–|–|–|_._144|_._074|_._454|_._915|_−._001|
|||_±_.020|_±_.022|_±_.019|_±_.011||||_±_.008|_±_.006|_±_.015|_±_.005|_±_.006|
||Bothenesunseen|<sup>**</sup>|44|41|2||||1|4|42||1|
||g|_._**550**<br>_±_.025|_._6<br>_±_.047|_._7<br>_±_.031|_._50<br>_±_.018|–|–|–|_._76<br>_±_.015|_._09<br>_±_.010|_._9<br>_±_.030|_._937<br>_±_.008|_._08<br>_±_.024|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._295<sup>ns</sup><br>_±_.013|_._149<br>_±_.015|_._050<br>_±_.009|_._000<br>_±_.001|_._056<br>_±_.011|_._075<br>_±_.012|_._**334**<br>_±_.019|_._113<br>_±_.011|_._104<br>_±_.012|_._201<br>_±_.009|_._823<br>_±_.005|_._004<br>_±_.004|
||Unseen pert.|_._**156**<sup>***</sup><br>|_._081<br>|_._038<br>|_._000<br>|–|–|–|_._078<br>|_._068<br>|_._060<br>|_._808<br>|_._001<br>|
|**ine**|Unseendonor|_±_.012<br>**200**<sup>ns</sup>|_±_.008<br>120|_±_.007<br>063|_±_.001<br>002|099|083|200|_±_.009<br>091|_±_.011<br>053|_±_.005<br>159|_±_.004<br>807|_±_.004<br>_−._011|
|**ok**|<br>|_._<br>_±_.017<br>|_._<br>_±_.014|_._<br>_±_.008|_._<br>_±_.001|_._<br>_±_.014|_._<br>_±_.013|_._<br>_±_.016|_._<br>_±_.010|_._<br>_±_.012|_._<br>_±_.010|_._<br>_±_.005|_±_.004|
|**yt**|Unseen cell type|_._**293**<sup>***</sup>|_._171|_._054|_._001|_._062|_._116|_._248|_._107|_._085|_._210|_._802|_._010|
|**C**||_±_.015|_±_.015|_±_.007|_±_.001|_±_.013|_±_.011|_±_.015|_±_.011|_±_.012|_±_.010|_±_.004|_±_.004|
|Dong PBMC|Unseen pert./cell|_._**558**<sup>*</sup><br>_±_095|_._462<br>_±_081|_._226<br>_±_048|_._159<br>_±_012|_._368<br>_±_077|_._421<br>_±_092|_._422<br>_±_108|_._383<br>_±_051|_._425<br>_±_058|_._391<br>_±_080|_._823<br>_±_025|_._008<br>_±_016|
||Unseen pert.|.<br>_._**474**<sup>ns</sup>|.<br>_._353|.<br>_._157|.<br>_._121|.<br>–|.<br>–|.<br>–|.<br>_._269|.<br>_._226|.<br>_._345|.<br>_._827|.<br>_._010|
|||_±_.063|_±_.027|_±_.028|_±_.013||||_±_.022|_±_.026|_±_.040|_±_.013|_±_.013|
||Unseen donor|_._**582**<sup>*</sup>|_._367|_._155|_._142|_._386|_._315|_._536|_._315|_._353|_._469|_._866|_−._009|
|||_±_.048|_±_.034|_±_.018|_±_.011|_±_.037|_±_.037|_±_.052|_±_.023|_±_.029|_±_.039|_±_.010|_±_.006|
||Unseen cell type|_._**529**<sup>ns</sup>|_._378|_._272|_._143|_._360|_._307|_._522|_._310|_._379|_._502|_._875|_._010|
|||_±_.058|_±_.032|_±_.026|_±_.014|_±_.036|_±_.036|_±_.061|_±_.027|_±_.038|_±_.043|_±_.012|_±_.008|
|**l**<br>|Withitd|<sup>***</sup>|||||||||||004|
|**ica**<br>TISCH2|n suy|_._**530**<br>_±_.011|–|–|–|–|–|–|_·_|_._240<br>_±_.007|_._225<br>_±_.007|_._866<br>_±_.002|_−._<br>_±_.003|
|**lin**|Cross study|_._**283**<sup>ns</sup>|–|–|–|–|–|–|_·_|_._201<br>|_._048|_._880|_._011|
|**C**||_±_.019||||||||_±_.007|_±_.006|_±_.003|_±_.006|



66 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.10** _|_ **DEG** _𝑅_<sup>2</sup> **(** _𝑘_ = 10 **) across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. Pairs with _𝑅_<sup>2</sup> _< −_ 1 are excluded before averaging. A blank entry means no score was produced. 

|**Dataset**|**Split**|**CG**<br>|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**957**<sup>***</sup><br>_±_.015|_._884<br>_±_.021|_·_|_·_|_._879<br>_±_.025|_._848<br>_±_.037|_._874<br>_±_.032|_._869<br>_±_.021|_._705<br>_±_.033|_._907<br>_±_.021|_._998<br>_±_.000|_._653<br>_±_.039|
||Unseen pert.|_._**821**<sup>ns</sup><br>_±_.023|_._801<br>_±_.024|_·_|_·_|–|–|–|_._805<br>_±_.024|_._526<br>_±_.049|_._754<br>_±_.034|_._999<br>_±_.000|_._667<br>_±_.061|
||Uhi|529<sup>ns</sup>|511|||–|–|–|**537**|285|440|998|274|
||nseen mecansm|_._<br>_±_.108|_._<br>_±_.108|_·_|_·_||||_._<br>_±_.105|_._<br>_±_.097|_._<br>_±_.119|_._<br>_±_.000|_._<br>_±_.123|
||Unseen cell line|_._**870**<sup>ns</sup>|_._219|_·_|_·_|_._393|_._421|_._852|_._325|_._438|_._862|_._998|_._565|
|**al**||_±_.014|_±_.046|||_±_.040|_±_.038|_±_.019|_±_.038|_±_.028|_±_.019|_±_.000|_±_.031|
|**ic**<br>EmeraldBay|Unseen pert./cell|_._875|_._661|_·_|_·_|_._870|_._**888**|_._858|_._405|_._546|_._880|_._990|_._705|
|**em**||_±_.023|_±_.075|||_±_.024|_±_.012|_±_.040|_±_.157|_±_.085|_±_.051|_±_.002|_±_.082|
|**Ch**|Unseen pert.|_._**750**<br>_±_110|_._722<br>_±_114|_·_|_·_|–|–|–|_._580<br>_±_185|_._688<br>_±_132|_._748<br>_±_125|_._989<br>_±_006|_._716<br>_±_133|
||Unseen mechanism|.<br>_._807<br>_±_.004|.<br>_._**808**<br>_±_.045|_·_|_·_|–|–|–|.<br>_._512<br>_±_.128|.<br>_._686<br>_±_.028|.<br>_._857<br>_±_.021|.<br>_._995<br>_±_.001|.<br>_._793<br>_±_.017|
||Unseen cell line|_._**831**<sup>*</sup>|_._554|_·_|_·_|_._520|_._652|_._819|_._444|_._487|_._822|_._990|_._628|
|||_±_.024|_±_.040|||_±_.034|_±_.034|_±_.025|_±_.047|_±_.044|_±_.031|_±_.001|_±_.048|
|SciPlex|Unseen pert./cell|_._**806**<sup>***</sup>|_._530|_·_|_·_|_._406|_._650|_._749|_._624|_._508|_._739|_._991|_._736|
|||_±_.027|_±_.038|||_±_.048|_±_.040|_±_.032|_±_.039|_±_.039|_±_.033|_±_.001|_±_.032|
||Unseen pert.|_._**825**<sup>***</sup>|_._567|_·_|_·_|–|–|–|_._614|_._536|_._805|_._992|_._790|
|||_±_.028|_±_.037||||||_±_.044|_±_.034|_±_.027|_±_.002|_±_.027|
||Unseen mechanism|_._**872**<sup>***</sup>|_._648|_·_|_·_|–|–|–|_._740|_._568|_._837|_._994|_._825|
|||_±_.045|_±_.046||||||_±_.055|_±_.103|_±_.046|_±_.001|_±_.046|
|L1000|Unseen pert./cell|_._**631**<sup>***</sup>|_._350|_·_|_·_|_·_|_·_|_._597|_._349|_._284|_._491|_._866|_._239|
|||_±_.010|_±_.011|||||_±_.012|_±_.012|_±_.014|_±_.012|_±_.016|_±_.014|
||Unseen pert.|_._**582**<sup>***</sup><br>_±_.013|_._259<br>_±_.011|_·_|_·_|–|–|–|_._359<br>_±_.012|_._327<br>_±_.015|_._383<br>_±_.015|_._899<br>_±_.013|_._295<br>_±_.015|
|||<sup>***</sup>||||||||||||
||Unseen cell line|_._**382**<br>_±_.024|_._045<br>_±_.020|_·_|_·_|_·_|_·_|_._381<br>_±_.024|_._184<br>_±_.022|_._266<br>_±_.026|_._352<br>_±_.025|_._734<br>_±_.035|_._276<br>_±_.024|
|Nadig/Repl.|HepG2|_._**883**<sup>ns</sup>|_._880|_._795|_−._708|–|–|–|_._742|_._686|_._778|_._993|_._602|
|||_±_.013|_±_.011|_±_.021|_±_.020||||_±_.026|_±_.036|_±_.023|_±_.001|_±_.036|
|||<sup>***</sup>|||739|||||||||
||Jurkat|_._**942**<br>_±_.007|_._902<br>_±_.009|_._905<br>_±_.010|_−._<br>_±_.028|–|–|–|_._856<br>_±_.018|_._890<br>_±_.015|_._907<br>_±_.010|_._998<br>_±_.000|_._865<br>_±_.013|
|**ic**||<sup>***</sup>|||763|||||||||
|**net**|K562|_._**939**<br>_±_.009|_._899<br>_±_.010|_._911<br>_±_.010|_−._<br>_±_.025|–|–|–|_._792<br>_±_.022|_._817<br>_±_.015|_._908<br>_±_.010|_._998<br>_±_.000|_._877<br>_±_.012|
|**e**||<sup>*</sup>|||667|||||||||
|**G**|RPE1|_._**896**<br>_±_.013|_._874<br>_±_.015|_._825<br>_±_.015|_−._<br>_±_.015|–|–|–|_._797<br>_±_.019|_._731<br>_±_.023|_._855<br>_±_.014|_._994<br>_±_.001|_._595<br>_±_.031|
|VCC|UnseengeneKD|**694**<sup>***</sup>|654|647|_−_579|–|–|–|328|632|648|999|638|
|||_._<br>_±_.028|_._<br>_±_.029|_._<br>_±_.030|_._<br>_±_.035||||_._<br>_±_.044|_._<br>_±_.031|_._<br>_±_.030|_._<br>_±_.000|_._<br>_±_.030|
|N|Bothgenesseen|**910**<sup>***</sup>|699|798|_−_957|–|–|–|345|651|850|998|618|
|orman||_._<br>_±_.019|_._<br>_±_.087|_._<br>_±_.030|_._<br>_±_.000||||_._<br>_±_.097|_._<br>_±_.053|_._<br>_±_.028|_._<br>_±_.000|_._<br>_±_.079|
||Onegeneseen|**885**<sup>***</sup>|820|833|_−_736|–|–|–|501|741|869|997|753|
|||_._<br>_±_.010|_._<br>_±_.015|_._<br>_±_.016|_._<br>_±_.075||||_._<br>_±_.035|_._<br>_±_.019|_._<br>_±_.012|_._<br>_±_.000|_._<br>_±_.021|
||Bothgenesunseen|**918**<sup>ns</sup>|878|901|_−_820|–|–|–|475|813|883|997|830|
|||_._<br>_±_.019|_._<br>_±_.025|_._<br>_±_.018|_._<br>_±_.040||||_._<br>_±_.123|_._<br>_±_.052|_._<br>_±_.025|_._<br>_±_.001|_._<br>_±_.035|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._836<sup>ns</sup><br>_±_.022|_._741<br>_±_.029|_._646<br>_±_.036|_−._784<br>_±_.048|_._537<br>_±_.044|_._590<br>_±_.040|_._**885**<br>_±_.023|_._693<br>_±_.031|_._702<br>_±_.028|_._879<br>_±_.024|_._995<br>_±_.000|_._794<br>_±_.027|
||Unseen pert.|_._**814**<sup>***</sup><br>|_._694<br>|_._678<br>|_−._794<br>|–|–|–|_._698<br>|_._716<br>|_._823<br>|_._994<br>|_._803<br>|
|**ine**|Unseendonor|_±_.020<br>904<sup>ns</sup>|_±_.031<br>718|_±_.025<br>646|_±_.026<br>_−._764|498|603|**906**|_±_.027<br>667|_±_.025<br>761|_±_.027<br>903|_±_.001<br>994|_±_.031<br>818|
|**k**||_._<br>_±_013|_._<br>_±_029|_._<br>_±_022|_±_034|_._<br>_±_040|_._<br>_±_036|_._<br>_±_014|_._<br>_±_028|_._<br>_±_023|_._<br>_±_013|_._<br>_±_001|_._<br>_±_023|
|**to**|Unseen cell type|.<br>_._**946**<sup>ns</sup>|.<br>_._827|.<br>_._654|.<br>_−._757|.<br>_._555|.<br>_._684|.<br>_._913|.<br>_._701|.<br>_._768|.<br>_._908|.<br>_._994|.<br>_._799|
|**y**||_±_006|_±_013|_±_023|_±_034|_±_047|_±_038|_±_018|_±_024|_±_015|_±_017|_±_000|_±_028|
|**C**<br>Dong PBMC|Unseen pert./cell|.<br>798<sup>ns</sup>|.<br>835|.<br>545|.<br>_−._806|.<br>**879**|.<br>877|.<br>580|.<br>871|.<br>822|.<br>894|.<br>995|.<br>367|
|||_._<br>_±_082|_._<br>_±_043|_._<br>_±_104|_±_002|_._<br>_±_041|_._<br>_±_065|_._<br>_±_105|_._<br>_±_053|_._<br>_±_021|_._<br>_±_038|_._<br>_±_002|_._<br>_±_179|
||Unseen pert.|.<br>_._**784**<sup>ns</sup><br>_±_050|.<br>_._521<br>_±_077|.<br>_._348<br>_±_090|.<br>_−._653<br>_±_058|.<br>–|.<br>–|.<br>–|.<br>_._610<br>_±_061|.<br>_._400<br>_±_093|.<br>_._681<br>_±_077|.<br>_._992<br>_±_002|.<br>_._310<br>_±_114|
||Unseen donor|.<br>_._881<sup>ns</sup>|.<br>_._857|.<br>_._718|.<br>_−._479|_._822|_._898|_._**916**|.<br>_._789|.<br>_._780|.<br>_._900|.<br>_._997|.<br>_._598|
|||_±_.025|_±_.021|_±_.030|_±_.112|_±_.030|_±_.030|_±_.015|_±_.067|_±_.031|_±_.033|_±_.001|_±_.047|
||Unseen cell type|_._871<sup>ns</sup>|_._782|_._685|_−._713|_._871|_._912|_._**946**|_._728|_._685|_._953|_._997|_._508|
|||_±_.024|_±_.051|_±_.057|_±_.144|_±_.013|_±_.012|_±_.006|_±_.031|_±_.052|_±_.005|_±_.000|_±_.100|
|**ical**<br>TISCH2|Within study|_._**585**<sup>***</sup><br>_±_.019|–|–|–|–|–|–|_·_|_._217<br>_±_.023|_._515<br>_±_.021|_._935<br>_±_.012|_._258<br>_±_.024|
|**lin**|Cross study|_._**201**<sup>ns</sup>|–|–|–|–|–|–|_·_|_._095|_._274|_._962|_._287|
|**C**||_±_.037||||||||_±_.035|_±_.033|_±_.009|_±_.031|



67 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.10** _|_ **DEG** _𝑅_<sup>2</sup> **, continued.** _𝑘_ = 20. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**964**<sup>***</sup><br>_±_.011|_._914<br>_±_.015|_·_|_·_|_._912<br>_±_.015|_._902<br>_±_.016|_._906<br>_±_.021|_._888<br>_±_.021|_._752<br>_±_.021|_._930<br>_±_.013|_._998<br>_±_.000|_._775<br>_±_.025|
||Unseen pert.|_._853<sup>ns</sup><br>_±_.026|_._843<br>_±_.021|_·_|_·_|–|–|–|_._**857**<br>_±_.018|_._619<br>_±_.042|_._833<br>_±_.025|_._999<br>_±_.000|_._754<br>_±_.044|
||Unseen mechanism|_._**674**<sup>ns</sup><br>_±_.066|_._646<br>_±_.071|_·_|_·_|–|–|–|_._669<br>_±_.069|_._457<br>_±_.057|_._593<br>_±_.080|_._998<br>_±_.000|_._491<br>_±_.079|
||Unseen cell line|_._**893**<sup>ns</sup>|_._254|_·_|_·_|_._438|_._477|_._881|_._383|_._517|_._886|_._998|_._677|
|**al**<br>||_±_.011|_±_.039|||_±_.029|_±_.025|_±_.014|_±_.028|_±_.020|_±_.016|_±_.000|_±_.026|
|**ic**<br>EmeraldBay|Unseen pert./cell|_._892|_._712|_·_|_·_|_._870|_._**894**|_._881|_._499|_._678|_._893|_._991|_._757|
|**em**||_±_.025|_±_.063|||_±_.025|_±_.012|_±_.036|_±_.142|_±_.050|_±_.045|_±_.002|_±_.080|
|**Ch**|Unseen pert.|_._**831**<br>_±_058|_._798<br>_±_078|_·_|_·_|–|–|–|_._616<br>_±_155|_._758<br>_±_077|_._825<br>_±_069|_._993<br>_±_002|_._808<br>_±_065|
||Unseen mechanism|.<br>_._**849**|.<br>_._827|_·_|_·_|–|–|–|.<br>_._494|.<br>_._728|.<br>_._869|.<br>_._995|.<br>_._821|
|||_±_.010|_±_.045||||||_±_.201|_±_.068|_±_.009|_±_.001|_±_.006|
||Unseen cell line|_._**865**<sup>*</sup>|_._597|_·_|_·_|_._556|_._665|_._862|_._463|_._597|_._878|_._991|_._743|
|||_±_.018|_±_.033|||_±_.028|_±_.029|_±_.016|_±_.044|_±_.026|_±_.017|_±_.001|_±_.030|
|SciPlex|Unseen pert./cell|_._**859**<sup>***</sup>|_._595|_·_|_·_|_._445|_._725|_._788|_._648|_._586|_._803|_._993|_._781|
|||_±_.018|_±_.033|||_±_.043|_±_.030|_±_.029|_±_.033|_±_.030|_±_.023|_±_.001|_±_.029|
||Unseen pert.|_._**859**<sup>***</sup>|_._640|_·_|_·_|–|–|–|_._658|_._611|_._813|_._994|_._799|
|||_±_.023|_±_.033||||||_±_.041|_±_.028|_±_.032|_±_.001|_±_.033|
||Unseen mechanism|_._**849**<sup>***</sup>|_._638|_·_|_·_|–|–|–|_._689|_._559|_._817|_._995|_._806|
|||_±_.054|_±_.068||||||_±_.061|_±_.084|_±_.059|_±_.001|_±_.060|
|L1000|Unseen pert./cell|_._**614**<sup>***</sup>|_._323|_·_|_·_|_·_|_·_|_._590|_._316|_._251|_._461|_._953|_._192|
|||_±_.009|_±_.010|||||_±_.011|_±_.011|_±_.014|_±_.012|_±_.008|_±_.014|
||Unseen pert.|_._**574**<sup>***</sup><br>|_._240<br>|_·_|_·_|–|–|–|_._327<br>|_._326<br>|_._376<br>|_._957<br>|_._280<br>|
|||_±_.012|_±_.011||||||_±_.012|_±_.013|_±_.014|_±_.007|_±_.014|
||Unseen cell line|_._356<sup>ns</sup><br>_±_.022|_−._026<br>_±_.019|_·_|_·_|_·_|_·_|_._**357**<br>_±_.022|_._164<br>_±_.020|_._247<br>_±_.022|_._324<br>_±_.023|_._970<br>_±_.012|_._249<br>_±_.022|
|Nadig/Repl.|HepG2|_._**914**<sup>ns</sup><br>|_._906<br>|_._853<br>|_−._709<br>|–|–|–|_._788<br>|_._763<br>|_._847<br>|_._995<br>|_._679<br>|
|||_±_.009|_±_.008|_±_.014|_±_.017||||_±_.019|_±_.025|_±_.014|_±_.001|_±_.028|
|**c**|Jurkat|_._**956**<sup>***</sup><br>_±_.005|_._897<br>_±_.007|_._928<br>_±_.006|_−._749<br>_±_.035|–|–|–|_._885<br>_±_.011|_._918<br>_±_.009|_._932<br>_±_.006|_._998<br>_±_.000|_._897<br>_±_.008|
|**ti**|K562|**948**<sup>***</sup>|904|925|_−_755|–|–|–|764|823|924|998|895|
|**ne**||_._<br>_±_.007|_._<br>_±_.009|_._<br>_±_.008|_._<br>_±_.027||||_._<br>_±_.020|_._<br>_±_.013|_._<br>_±_.008|_._<br>_±_.000|_._<br>_±_.010|
|**e**|RPE1|**920**<sup>***</sup>|899|860|_−_650|–|–|–|826|776|889|995|669|
|**G**||_._<br>_±_.008|_._<br>_±_.006|_._<br>_±_.010|_._<br>_±_.015||||_._<br>_±_.012|_._<br>_±_.016|_._<br>_±_.010|_._<br>_±_.001|_._<br>_±_.022|
|VCC|Unseen gene KD|**798**<sup>***</sup>|772|770|_−._616|–|–|–|400|761|771|1000|763|
|||_._<br>_±_.021|_._<br>_±_.022|_._<br>_±_.022|_±_.032||||_._<br>_±_.038|_._<br>_±_.023|_._<br>_±_.022|_._<br>_±_.000|_._<br>_±_.023|
|Norman|Both genes seen|**931**<sup>***</sup>|838|843|_−._898|–|–|–|469|752|898|999|770|
|||_._<br>_±_.016|_._<br>_±_.026|_._<br>_±_.029|_±_.000||||_._<br>_±_.059|_._<br>_±_.021|_._<br>_±_.017|_._<br>_±_.000|_._<br>_±_.031|
||One gene seen|**912**<sup>***</sup>|865|875|_−._795|–|–|–|509|794|901|998|814|
|||_._<br>_±_.007|_._<br>_±_.010|_._<br>_±_.010|_±_.070||||_._<br>_±_.026|_._<br>_±_.012|_._<br>_±_.008|_._<br>_±_.000|_._<br>_±_.014|
||Both genes unseen|**935**<sup>*</sup>|899|922|_−._792|–|–|–|608|818|906|997|857|
|||_._<br>_±_.016|_._<br>_±_.023|_._<br>_±_.015|_±_.031||||_._<br>_±_.054|_._<br>_±_.050|_._<br>_±_.021|_._<br>_±_.001|_._<br>_±_.030|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._878<sup>ns</sup><br>_±_.013|_._767<br>_±_.026|_._678<br>_±_.026|_−._843<br>_±_.026|_._545<br>_±_.043|_._602<br>_±_.039|_._**923**<br>_±_.010|_._702<br>_±_.031|_._725<br>_±_.021|_._884<br>_±_.022|_._995<br>_±_.000|_._787<br>_±_.033|
||Unseen pert.|**843**<sup>***</sup>|720|694|_−._812|–|–|–|717|717|855|994|838|
|||_._<br>015|_._<br>024|_._<br>018|022||||_._<br>022|_._<br>023|_._<br>02|_._<br>000|_._<br>023|
|**ine**|Unseen donor|_±_.<br>_._**915**<sup>ns</sup>|_±_.<br>_._729|_±_.<br>_._665|_±_.<br>_−._801|_._536|_._618|_._911|_±_.<br>_._678|_±_.<br>_._767|_±_.<br>_._908|_±_.<br>_._995|_±_.<br>_._825|
|**k**||_±_012|_±_025|_±_019|_±_029|_±_039|_±_033|_±_014|_±_024|_±_018|_±_014|_±_000|_±_029|
|**yto**|Unseen cell type|.<br>_._**951**<sup>ns</sup>|.<br>_._850|.<br>_._680|.<br>_−._754|.<br>_._586|.<br>_._733|.<br>_._923|.<br>_._731|.<br>_._786|.<br>_._920|.<br>_._994|.<br>_._822|
|**C**||_±_.005|_±_.010|_±_.018|_±_.028|_±_.041|_±_.027|_±_.015|_±_.018|_±_.011|_±_.014|_±_.000|_±_.027|
|Dong PBMC|Unseen pert./cell|_._862<sup>ns</sup>|_._910|_._746|_−._691|_._918|_._**940**|_._771|_._815|_._875|_._934|_._996|_._630|
|||_±_.033|_±_.016|_±_.061|_±_.083|_±_.020|_±_.019|_±_.055|_±_.053|_±_.012|_±_.017|_±_.001|_±_.109|
||Unseen pert.|_._**800**<sup>ns</sup>|_._622|_._533|_−._585|–|–|–|_._649|_._559|_._746|_._993|_._509|
|||_±_.048|_±_.076|_±_.078|_±_.074||||_±_.060|_±_.080|_±_.067|_±_.002|_±_.083|
||Unseen donor|_._902<sup>ns</sup><br>_±_.026|_._905<br>_±_.015|_._814<br>_±_.020|_−._450<br>_±_.094|_._865<br>_±_.029|_._924<br>_±_.026|_._**937**<br>_±_.017|_._823<br>_±_.035|_._817<br>_±_.032|_._928<br>_±_.026|_._998<br>_±_.000|_._741<br>_±_.031|
||Unseen cell type|_._897<sup>ns</sup>|_._850|_._797|_−._661<br>|_._891|_._915|_._**959**|_._736|_._774|_._962|_._998|_._684|
|||_±_.018|_±_.029|_±_.033|_±_.073|_±_.010|_±_.013|_±_.005|_±_.026|_±_.029|_±_.005|_±_.000|_±_.060|
|**l**<br>|Withinstud|<sup>***</sup>||||||||||||
|**ica**<br>TISCH2|y|_._**648**<br>_±_.018|–|–|–|–|–|–|_·_|_._278<br>_±_.021|_._586<br>_±_.018|_._934<br>_±_.013|_._345<br>_±_.021|
|**lin**|Cross study|_._**222**<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._180<br>|_._325<br>|_._968<br>|_._309<br>|
|**C**||_±_.036||||||||_±_.030|_±_.029|_±_.008|_±_.030|



68 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.10** _|_ **DEG** _𝑅_<sup>2</sup> **, continued.** _𝑘_ = 50. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**968**<sup>***</sup><br>_±_.010|_._932<br>_±_.012|_·_|_·_|_._928<br>_±_.013|_._918<br>_±_.012|_._927<br>_±_.017|_._916<br>_±_.014|_._790<br>_±_.014|_._944<br>_±_.010|_._998<br>_±_.000|_._839<br>_±_.018|
||Unseen pert.|_._894<sup>ns</sup><br>_±_.016|_._890<br>_±_.014|_·_|_·_|–|–|–|_._**894**<br>_±_.011|_._691<br>_±_.033|_._875<br>_±_.014|_._999<br>_±_.000|_._837<br>_±_.022|
||Unseen mechanism|_._**750**<sup>ns</sup><br>_±_.048|_._731<br>_±_.053|_·_|_·_|–|–|–|_._737<br>_±_.054|_._568<br>_±_.040|_._685<br>_±_.063|_._998<br>_±_.000|_._621<br>_±_.060|
||Unseen cell line|_._**914**<sup>ns</sup>|_._338|_·_|_·_|_._491|_._534|_._906|_._456|_._597|_._910|_._998|_._775|
|**al**||_±_.010|_±_.033|||_±_.023|_±_.019|_±_.012|_±_.021|_±_.015|_±_.013|_±_.000|_±_.023|
|**ic**<br>EmeraldBay|Unseen pert./cell|_._907|_._788|_·_|_·_|_._895|_._903|_._**909**|_._638|_._730|_._912|_._991|_._815|
|**em**||_±_.015|_±_.051|||_±_.019|_±_.016|_±_.027|_±_.097|_±_.034|_±_.032|_±_.001|_±_.058|
|**Ch**|Unseen pert.|_._**888**<br>_±_026|_._843<br>_±_039|_·_|_·_|–|–|–|_._644<br>_±_073|_._778<br>_±_044|_._879<br>_±_03|_._993<br>_±_001|_._866<br>_±_029|
||Unseen mechanism|.<br>_._**887**<br>_±_.014|.<br>_._864<br>_±_.031|_·_|_·_|–|–|–|.<br>_._558<br>_±_.120|.<br>_._732<br>_±_.003|.<br>_._896<br>_±_.002|.<br><br>_._996<br>_±_.001|.<br>_._863<br>_±_.001|
||Unseencellline|872<sup>ns</sup>|671|_·_|_·_|618|713|**895**|538|642|885|992|819|
||<br>|_._<br>_±_.028|_._<br>_±_.022|||_._<br>_±_.019|_._<br>_±_.022|_._<br>_±_.011|_._<br>_±_.031|_._<br>_±_.024|_._<br>_±_.026|_._<br>_±_.001|_._<br>_±_.019|
|SiPl|Unseen pert./cell|**893**<sup>***</sup>|632|_·_|_·_|526|785|855|712|660|866|993|851|
|cex||_._<br>_±_.015|_._<br>_±_.031|||_._<br>_±_.032|_._<br>_±_.019|_._<br>_±_.017|_._<br>_±_.023|_._<br>_±_.019|_._<br>_±_.014|_._<br>_±_.001|_._<br>_±_.017|
||Unseen pert.|_._**903**<sup>***</sup><br>|_._676<br>|_·_|_·_|–|–|–|_._739<br>|_._624<br>|_._865<br>|_._994<br>|_._853<br>|
|||_±_.014<br>|_±_.031||||||_±_.027|_±_.021|_±_.022|_±_.001|_±_.023|
||Unseen mechanism|_._**882**<sup>***</sup><br>_±_.044|_._688<br>_±_.061|_·_|_·_|–|–|–|_._757<br>_±_.050|_._633<br>_±_.051|_._867<br>_±_.048|_._996<br>_±_.001|_._858<br>_±_.049|
|L1000|Unseen pert./cell|_._**609**<sup>***</sup><br>|_._310<br>|_·_|_·_|_·_|_·_|_._585<br>|_._315<br>|_._270<br>|_._471<br>|_._977<br>|_._209<br>|
|||_±_.009|_±_.010|||||_±_.011|_±_.009|_±_.013|_±_.01|_±_.003|_±_.013|
||Unseen pert.|_._**578**<sup>***</sup><br>|_._224<br>|_·_|_·_|–|–|–|_._337<br>|_._350<br>|_._405<br>|_._975<br>|_._309<br>|
|||_±_.012|_±_.010||||||_±_.010|_±_.012|_±_.013|_±_.002|_±_.013|
||Unseen cell line|_._**362**<sup>***</sup><br>_±_.020|_−._121<br>_±_.017|_·_|_·_|_·_|_·_|_._362<br>_±_.020|_._119<br>_±_.018|_._280<br>_±_.019|_._351<br>_±_.020|_._983<br>_±_.008|_._279<br>_±_.019|
|Nadig/Repl.|HepG2|_._**927**<sup>***</sup><br>|_._904<br>|_._875<br>|_−._653<br>|–|–|–|_._789<br>|_._807<br>|_._877<br>|_._995<br>|_._734<br>|
|||_±_.007|_±_.006|_±_.010|_±_.018||||_±_.012|_±_.016|_±_.010|_±_.001|_±_.017|
||Jurkat|**960**<sup>***</sup>|883|938|_−_714|–|–|–|885|930|943|998|916|
|**c**||_._<br>_±_.004|_._<br>_±_.006|_._<br>_±_.004|_._<br>_±_.044||||_._<br>_±_.007|_._<br>_±_.006|_._<br>_±_.004|_._<br>_±_.000|_._<br>_±_.005|
|**ti**|K562|**964**<sup>***</sup>|917|949|_−_728|–|–|–|775|838|950|998|926|
|**ne**||_._<br>_±_.003|_._<br>_±_.005|_._<br>_±_.004|_._<br>_±_.027||||_._<br>_±_.014|_._<br>_±_.011|_._<br>_±_.004|_._<br>_±_.000|_._<br>_±_.005|
|**e**|RPE1|**939**<sup>***</sup>|893|886|_−._649|–|–|–|827|817|916|995|745|
|**G**||_._<br>_±_.005|_._<br>_±_.005|_._<br>_±_.007|_±_.016||||_._<br>_±_.010|_._<br>_±_.011|_._<br>_±_.006|_._<br>_±_.001|_._<br>_±_.015|
|VCC|Unseen gene KD|**882**<sup>***</sup>|865|866|_−._692|–|–|–|484|860|868|1000|862|
|||_._<br>_±_.013|_._<br>_±_.014|_._<br>_±_.014|_±_.036||||_._<br>_±_.027|_._<br>_±_.015|_._<br>_±_.014|_._<br>_±_.000|_._<br>_±_.015|
|Norman|Both genes seen|_._**951**<sup>**</sup>|_._911|_._913|_−._965|–|–|–|_._572|_._824|_._937|_._999|_._865|
|||_±_.009<br>|_±_.014|_±_.014|_±_.000||||_±_.033|_±_.014|_±_.010|_±_.000|_±_.018|
||One gene seen|**943**<sup>***</sup>|914|916|_−._701|–|–|–|583|846|937|998|877|
|||_._<br>_±_.004|_._<br>_±_.007|_._<br>_±_.008|_±_.061||||_._<br>_±_.015|_._<br>_±_.009|_._<br>_±_.005|_._<br>_±_.000|_._<br>_±_.011|
||Both genes unseen|_._**943**<sup>*</sup>|_._914|_._931|_−._814|–|–|–|_._576|_._842|_._919|_._997|_._873|
|||_±_.010|_±_.013|_±_.011|_±_.067||||_±_.054|_±_.029|_±_.011|_±_.001|_±_.014|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._910<sup>ns</sup><br>_±_.009<br>|_._789<br>_±_.020|_._705<br>_±_.019|_−._803<br>_±_.025|_._581<br>_±_.037|_._613<br>_±_.038|_._**946**<br>_±_.006|_._742<br>_±_.022|_._740<br>_±_.016|_._910<br>_±_.015|_._994<br>_±_.000|_._832<br>_±_.027|
||Unseen pert.|**880**<sup>***</sup>|751|708|_−._747|–|–|–|742|744|895|994|883|
|||_._<br>_±_011|_._<br>_±_020|_._<br>_±_014|_±_021||||_._<br>_±_018|_._<br>_±_016|_._<br>_±_01|_._<br>_±_000|_._<br>_±_015|
|**ine**|Unseen donor|.<br>_._**928**<sup>ns</sup>|.<br>_._752|.<br>_._680|.<br>_−._790|_._538|_._659|_._924|.<br>_._703|.<br>_._765|.<br>_._922|.<br>_._995|.<br>_._865|
|**k**||_±_.010|_±_.017|_±_.014|_±_.024|_±_.039|_±_.026|_±_.012|_±_.017|_±_.020|_±_.012|_±_.000|_±_.023|
|**yto**|Unseen cell type|_._**959**<sup>ns</sup>|_._871|_._696|_−._777|_._649|_._787|_._936|_._767|_._800|_._932|_._994|_._864|
|**C**||_±_.004|_±_.008|_±_.014|_±_.021|_±_.034|_±_.019|_±_.010|_±_.014|_±_.009|_±_.011|_±_.000|_±_.021|
|Dong PBMC|Unseen pert./cell|_._891<sup>ns</sup>|_._944|_._864|_−._495|_._937|_._**953**|_._881|_._789|_._908|_._949|_._997|_._810|
|||_±_.020|_±_.009|_±_.025|_±_.080|_±_.011|_±_.012|_±_.023|_±_.031|_±_.013|_±_.016|_±_.001|_±_.045|
||Unseen pert.|_._**878**<sup>ns</sup><br>_±_.023|_._759<br>_±_.063|_._731<br>_±_.060|_−._422<br>_±_.055|–|–|–|_._721<br>_±_.043|_._731<br>_±_.057|_._831<br>_±_.055|_._995<br>_±_.001|_._723<br>_±_.059|
|||<sup>ns</sup>|||510|||||||||
||Unseen donor|_._926<br>_±_.020|_._929<br>_±_.014|_._884<br>_±_.014|_−._<br>_±_.126|_._903<br>_±_.022|_._928<br>_±_.025|_._**956**<br>_±_.014|_._809<br>_±_.014|_._854<br>_±_.028|_._950<br>_±_.019|_._998<br>_±_.000|_._845<br>_±_.020|
||Unseencellte|<sup>ns</sup>|||_−_525|||||4|4||4|
||yp|_._911<br>|_._908<br>|_._896<br>|_._<br>|_._925<br>|_._936<br>|_._**972**<br>|_._703<br>|_._86<br>|_._97<br>|_._998<br>|_._81<br>|
|||_±_.017|_±_.014|_±_.014|_±_.073|_±_.006|_±_.008|_±_.003|_±_.017|_±_.015|_±_.003|_±_.000|_±_.029|
|**l**<br>TISCH2|Withinstudy|**686**<sup>***</sup>|–|–|–|–|–|–|_·_|351|634|935|507|
|**ica**<br>||_._<br>_±_.018||||||||_._<br>_±_.018|_._<br>_±_.018|_._<br>_±_.012|_._<br>_±_.017|
|**lin**|Cross study|_._**325**<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._247<br>|_._447<br>|_._972<br>|_._429<br>|
|**C**||_±_.031||||||||_±_.028|_±_.025|_±_.007|_±_.026|



69 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.10** _|_ **DEG** _𝑅_<sup>2</sup> **, continued.** _𝑘_ = 100. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP**|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**972**<sup>***</sup><br>_±_.008|_._948<br>_±_.010|_·_|_·_|_._939<br>_±_.010|_._936<br>_±_.009|_._945<br>_±_.013|_._937<br>_±_.010|_._812<br>_±_.015|_._954<br>_±_.007|_._998<br>_±_.000|_._882<br>_±_.016|
||Unseen pert.|_._**920**<sup>ns</sup><br>_±_.012|_._915<br>_±_.009|_·_|_·_|–|–|–|_._916<br>_±_.008|_._743<br>_±_.026|_._904<br>_±_.010|_._999<br>_±_.000|_._880<br>_±_.014|
||Unseen mechanism|_._**815**<sup>ns</sup><br>_±_.035|_._799<br>_±_.039|_·_|_·_|–|–|–|_._802<br>_±_.042|_._649<br>_±_.030|_._765<br>_±_.047|_._998<br>_±_.000|_._722<br>_±_.046|
|**al**<br>|Unseen cell line<br>|_._**929**<sup>*</sup><br>_±_.009|_._411<br>_±_.027|_·_|_·_|_._547<br>_±_.017|_._583<br>_±_.015|_._921<br>_±_.010|_._500<br>_±_.016|_._657<br>_±_.012|_._925<br>_±_.011|_._999<br>_±_.000|_._832<br>_±_.019|
|**emic**<br>EmeraldBay|Unseen pert./cell|_._**926**<br>_±_.012|_._807<br>_±_.050|_·_|_·_|_._909<br>_±_.016|_._906<br>_±_.018|_._924<br>_±_.022|_._647<br>_±_.083|_._755<br>_±_.024|_._922<br>_±_.025|_._991<br>_±_.001|_._843<br>_±_.045|
|**Ch**|Unseen pert.|_._**905**<br>1|_._854<br>1|_·_|_·_|–|–|–|_._647<br>4|_._792<br>|_._898<br>2|_._993<br>1|_._888<br>2|
||Unseen mechanism|_±_.06<br>_._**901**|_±_.03<br>_._870|_·_|_·_|–|–|–|_±_.06<br>_._633|_±_.037<br>_._756|_±_.0<br>_._906|_±_.00<br>_._995|_±_.00<br>_._881|
|||_±_.007|_±_.006||||||_±_.068|_±_.016|_±_.015|_±_.000|_±_.016|
||Unseen cell line|_._**887**<sup>**</sup>|_._702|_·_|_·_|_._637|_._724|_._856|_._567|_._677|_._897|_._992|_._824|
|||_±_.026|_±_.018|||_±_.017|_±_.020|_±_.038|_±_.025|_±_.022|_±_.023|_±_.001|_±_.028|
|SciPlex|Unseen pert./cell|_._**918**<sup>***</sup>|_._694|_·_|_·_|_._570|_._801|_._874|_._741|_._669|_._886|_._994|_._871|
|||_±_.008|_±_.021|||_±_.025|_±_.022|_±_.019|_±_.021|_±_.019|_±_.013|_±_.001|_±_.019|
||Unseen pert.|_._**923**<sup>***</sup>|_._707|_·_|_·_|–|–|–|_._768|_._675|_._896|_._995|_._886|
|||_±_.010<br>|_±_.027||||||_±_.021|_±_.015|_±_.016|_±_.001|_±_.017|
||Unseen mechanism|_._**907**<sup>***</sup>|_._731|_·_|_·_|–|–|–|_._789|_._673|_._896|_._996|_._890|
|||_±_.038|_±_.054||||||_±_.045|_±_.043|_±_.041|_±_.001|_±_.042|
|L1000|Unseen pert./cell|_._**618**<sup>***</sup>|_._295|_·_|_·_|_·_|_·_|_._603|_._309|_._305|_._490|_._977|_._249|
|||_±_.009<br>|_±_.010|||||_±_.010|_±_.008|_±_.012|_±_.010|_±_.003|_±_.012|
||Unseen pert.|_._**598**<sup>***</sup>|_._204|_·_|_·_|–|–|–|_._329|_._382|_._448|_._975|_._350|
|||_±_.010|_±_.010||||||_±_.009|_±_.012|_±_.012|_±_.002|_±_.012|
||Unseen cell line|_._379<sup>ns</sup><br>|_−._183<br>|_·_|_·_|_·_|_·_|_._**382**<br>|_._102<br>|_._306<br>|_._393<br>|_._985<br>|_._319<br>|
|||_±_.019|_±_.016|||||_±_.020|_±_.017|_±_.018|_±_.018|_±_.007|_±_.018|
|Nadig/Repl.|HepG2|_._**933**<sup>***</sup>|_._896|_._884|_−._700|–|–|–|_._784|_._825|_._888|_._995|_._757|
|||_±_.007|_±_.006|_±_.009|_±_.020||||_±_.010|_±_.014|_±_.009|_±_.001|_±_.015|
||Jurkat|_._**962**<sup>***</sup><br>|_._885<br>|_._943<br>|_−._687<br>|–|–|–|_._882<br>|_._933<br>|_._950<br>|_._998<br>|_._925<br>|
|**c**||_±_.004|_±_.004|_±_.004|_±_.046||||_±_.005|_±_.005|_±_.004|_±_.000|_±_.005|
|**eti**|K562|_._**969**<sup>***</sup>|_._925|_._958|_−._732|–|–|–|_._817|_._850|_._959|_._998|_._939|
|**n**||_±_.003|_±_.004|_±_.003|_±_.025||||_±_.009|_±_.010|_±_.003|_±_.000|_±_.004|
|**Ge**|RPE1|_._**947**<sup>***</sup><br>_±_.003|_._883<br>_±_.004|_._900<br>_±_.006|_−._710<br>_±_.018|–|–|–|_._823<br>_±_.006|_._844<br>_±_.009|_._928<br>_±_.005|_._996<br>_±_.000|_._792<br>_±_.012|
|VCC|Unseen gene KD|_._**921**<sup>***</sup><br>|_._908<br>|_._911<br>|_−._739<br>|–|–|–|_._509<br>|_._906<br>|_._913<br>|1_._000<br>|_._908<br>|
|||_±_.009|_±_.010|_±_.010|_±_.032||||_±_.024|_±_.010|_±_.010|_±_.000|_±_.011|
|Norman|Both genes seen|**961**<sup>ns</sup>|942|941|_−._871|–|–|–|642|854|958|999|910|
|||_._<br>_±_.007|_._<br>_±_.010|_._<br>_±_.011|_±_.009||||_._<br>_±_.024|_._<br>_±_.013|_._<br>_±_.007|_._<br>_±_.000|_._<br>_±_.014|
||One gene seen|**956**<sup>***</sup>|937|936|_−._730|–|–|–|631|868|952|998|906|
|||_._<br>_±_.003|_._<br>_±_.005|_._<br>_±_.006|_±_.067||||_._<br>_±_.010|_._<br>_±_.007|_._<br>_±_.004|_._<br>_±_.000|_._<br>_±_.009|
||Both genes unseen|**954**<sup>*</sup>|930|943|_−._865|–|–|–|606|858|936|997|897|
|||_._<br>_±_.007|_._<br>_±_.010|_._<br>_±_.009|_±_.046||||_._<br>_±_.037|_._<br>_±_.019|_._<br>_±_.009|_._<br>_±_.001|_._<br>_±_.011|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._924<sup>ns</sup><br>_±_.007|_._798<br>_±_.017|_._709<br>_±_.014|_−._803<br>_±_.025|_._592<br>_±_.038|_._636<br>_±_.033|_._**955**<br>_±_.005|_._756<br>_±_.017|_._754<br>_±_.013|_._927<br>_±_.011|_._994<br>_±_.000|_._872<br>_±_.020|
||Unseen pert.|**905**<sup>***</sup>|775|720|_−._795|–|–|–|767|765|921|994|913|
|||_._<br>007|_._<br>016|_._<br>010|020||||_._<br>014|_._<br>013|_._<br>00|_._<br>000|_._<br>010|
|**ine**|Unseen donor|_±_.<br>_._**938**<sup>ns</sup>|_±_.<br>_._776|_±_.<br>_._694|_±_.<br>_−._767|_._594|_._693|_._936|_±_.<br>_._731|_±_.<br>_._782|_±_.<br>_._934|_±_.<br>_._994|_±_.<br>_._891|
|**k**||_±_.008|_±_.012|_±_.011|_±_.020|_±_.033|_±_.023|_±_.009|_±_.012|_±_.015|_±_.009|_±_.000|_±_.019|
|**yto**|Unseen cell type|_._**964**<sup>ns</sup>|_._886|_._711|_−._770|_._694|_._825|_._949|_._790|_._808|_._946|_._993|_._898|
|**C**||_±_.003|_±_.006|_±_.010|_±_.020|_±_.026|_±_.012|_±_.007|_±_.011|_±_.007|_±_.007|_±_.000|_±_.015|
|Dong PBMC|Unseen pert./cell|_._895<sup>ns</sup>|_._950|_._900|_−._366|_._937|_._**950**|_._916|_._836|_._915|_._952|_._997|_._872|
|||_±_.026|_±_.011|_±_.018|_±_.034|_±_.017|_±_.015|_±_.017|_±_.034|_±_.018|_±_.020|_±_.001|_±_.026|
||Unseen pert.|_._**872**<sup>ns</sup><br>_±_.024|_._790<br>_±_.059|_._774<br>_±_.054|_−._486<br>_±_.064|–|–|–|_._734<br>_±_.042|_._791<br>_±_.040|_._853<br>_±_.038|_._994<br>_±_.001|_._749<br>_±_.057|
||Unseen donor|_._931<sup>ns</sup><br>_±_.027|_._941<br>_±_.013|_._914<br>_±_.016|_−._616<br>_±_.104|_._909<br>_±_.029|_._920<br>_±_.035|_._**957**<br>_±_.019|_._823<br>_±_.008|_._876<br>_±_.027|_._954<br>_±_.022|_._998<br>_±_.000|_._893<br>_±_.020|
||Unseencellte|<sup>ns</sup>|||540|||||||||
||yp|_._933<br>|_._929<br>|_._932<br>|_−._<br>|_._938<br>|_._945<br>|_._**979**<br>|_._772<br>|_._884<br>|_._981<br>|_._998<br>|_._905<br>|
|||_±_.011|_±_.010|_±_.008|_±_.088|_±_.006|_±_.006|_±_.002|_±_.013|_±_.009|_±_.002|_±_.000|_±_.016|
|**l**<br>TISCH2|Withinstudy|**721**<sup>***</sup>|–|–|–|–|–|–|_·_|408|666|936|579|
|**ica**<br>||_._<br>_±_.017||||||||_._<br>_±_.017|_._<br>_±_.018|_._<br>_±_.012|_._<br>_±_.017|
|**lin**|Cross study|_._**405**<sup>**</sup><br>|–|–|–|–|–|–|_·_|_._329<br>|_._526<br>|_._971<br>|_._525<br>|
|**C**||_±_.028||||||||_±_.024|_±_.022|_±_.007|_±_.021|



70 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.11** _|_ **DEG overlap (** _𝑛_ = 50 **) across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. 

|**Dataset**|**Split**|**CG**<br>|**TxPert **|**GEARS **|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._124<sup>ns</sup><br>_±_.009|_._046<br>_±_.006|_·_|_·_|_._000<br>_±_.000|_._000<br>_±_.000|_._**133**<br>_±_.009|_._001<br>_±_.001|_._012<br>_±_.002|_._049<br>_±_.005|_._371<br>_±_.015|_._001<br>_±_.000|
||Unseen pert.|_._**149**<sup>***</sup><br>_±_.008|_._041<br>_±_.005|_·_|_·_|–|–|–|_._000<br>_±_.000|_._010<br>_±_.002|_._034<br>_±_.003|_._355<br>_±_.013|_._001<br>_±_.001|
||Unseen mechanism|_._**148**<sup>***</sup><br>_±_.007|_._038<br>_±_.004|_·_|_·_|–|–|–|_._000<br>_±_.000|_._010<br>_±_.002|_._033<br>_±_.003|_._342<br>_±_.012|_._001<br>_±_.000|
|**l**|Unseen cell line|_._088<sup>ns</sup><br>|_._044<br>|_·_|_·_|_._000<br>|_._000<br>|_._**101**<br>|_._000<br>|_._025<br>|_._053<br>|_._437<br>|_._002<br>|
|**a**||_±_.007|_±_.005|||_±_.000|_±_.000|_±_.007|_±_.000|_±_.002|_±_.005|_±_.012|_±_.001|
|**emic**<br>EmeraldBay|Unseen pert./cell|_._**040**<sup>**</sup><br>_±_.006|_._011<br>_±_.004|_·_|_·_|_._002<br>_±_.001|_._002<br>_±_.001|_._020<br>_±_.004|_._005<br>_±_.002|_._004<br>_±_.002|_._026<br>_±_.005|_._118<br>_±_.014|_._000<br>_±_.000|
|**Ch**|Unseen pert.|_._**057**<sup>***</sup><br>|_._031<br>|_·_|_·_|–|–|–|_._003<br>|_._008<br>|_._018<br>|_._193<br>|_._000<br>|
||Unseenmechanism|_±_.005<br>_._**021**<sup>ns</sup>|_±_.005<br>_._009|_·_|_·_|–|–|–|_±_.001<br>_._004|_±_.002<br>_._003|_±_.003<br>_._004|_±_.013<br>_._083|_±_.000<br>_._000|
|||_±_.005|_±_.004||||||_±_.002|_±_.002|_±_.002|_±_.017|_±_.000|
||Unseen cell line|_._**047**<sup>***</sup><br>_±_.005|_._015<br>_±_.003|_·_|_·_|_._002<br>_±_.001|_._002<br>_±_.001|_._012<br>_±_.003|_._001<br>_±_.000|_._002<br>_±_.001|_._038<br>_±_.005|_._170<br>_±_.015|_._000<br>_±_.000|
|SciPlex|Unseen pert./cell|_._**043**<sup>***</sup>|_._006|_·_|_·_|_._004|_._001|_._000|_._001|_._005|_._023|_._126|_._000|
|||_±_.008|_±_.001|||_±_.001|_±_.001|_±_.000|_±_.001|_±_.001|_±_.004|_±_.014|_±_.000|
||Unseen pert.|_._**027**<sup>***</sup>|_._002|_·_|_·_|–|–|–|_._005|_._003|_._010|_._109|_._001|
|||_±_.005|_±_.001||||||_±_.004|_±_.001|_±_.002|_±_.013|_±_.000|
||Unseen mechanism|_._**032**<sup>*</sup><br>_±_.012|_._001<br>_±_.001|_·_|_·_|–|–|–|_._000<br>_±_.000|_._003<br>_±_.002|_._003<br>_±_.002|_._118<br>_±_.029|_._000<br>_±_.000|
|L1000|Unseen pert./cell|_._037<sup>ns</sup><br>_±_.004|_._034<br>_±_.003|_·_|_·_|_·_|_·_|_._**043**<br>_±_.004|_._003<br>_±_.002|_._003<br>_±_.001|_._041<br>_±_.004|_._137<br>_±_.009|_._000<br>_±_.000|
||Unseen pert.|_._**054**<sup>***</sup>|_._036|_·_|_·_|–|–|–|_._011|_._005|_._043|_._229|_._000|
|||_±_004|_±_003||||||_±_003|_±_002|_±_004|_±_011|_±_000|
||Unseen cell line|.<br>_._**014**<sup>ns</sup><br>_±_.004|.<br>_._010<br>_±_.003|_·_|_·_|_·_|_·_|_._013<br>_±_.004|.<br>_._002<br>_±_.002|.<br>_._000<br>_±_.000|.<br>_._012<br>_±_.003|.<br>_._024<br>_±_.006|.<br>_._000<br>_±_.000|
|Nadig/Repl.|HepG2|_._**057**<sup>***</sup><br>_±_.005|_._013<br>_±_.002|_._021<br>_±_.002|_._000<br>_±_.000|–|–|–|_._000<br>_±_.000|_._009<br>_±_.002|_._095<br>_±_.007|_._563<br>_±_.022|_._007<br>_±_.001|
||Jurkat|_._**034**<sup>**</sup>|_._014|_._007|_._000|–|–|–|_._000|_._016|_._037|_._602|_._006|
|||_±_.005|_±_.003|_±_.002|_±_.000||||_±_.000|_±_.002|_±_.004|_±_.018|_±_.002|
|**etic**|K562|_._**035**<sup>***</sup>|_._013|_._017|_._000|–|–|–|_._000|_._017|_._089|_._634|_._004|
|**n**||_±_.004|_±_.002|_±_.002|_±_.000||||_±_.000|_±_.002|_±_.007|_±_.011|_±_.001|
|**Ge**|RPE1|_._**036**<sup>***</sup>|_._007|_._016|_._000|–|–|–|_._000|_._013|_._071|_._512|_._009|
|||_±_.003|_±_.001|_±_.002|_±_.000||||_±_.000|_±_.002|_±_.006|_±_.020|_±_.002|
|VCC|Unseen gene KD|_._**065**<sup>**</sup><br>_±_.005|_._001<br>_±_.000|_._047<br>_±_.004|_._000<br>_±_.000|–|–|–|_._000<br>_±_.000|_._016<br>_±_.002|_._073<br>_±_.005|_._573<br>_±_.009|_._003<br>_±_.001|
|Norman|Both genes seen|_._041<sup>ns</sup><br>_±_.006|_._**046**<br>_±_.010|_._030<br>_±_.006|_._000<br>_±_.000|–|–|–|_._000<br>_±_.000|_._018<br>_±_.004|_._070<br>_±_.015|_._384<br>_±_.041|_._000<br>_±_.000|
||One gene seen|_._**051**<sup>**</sup>|_._029|_._037|_._000|–|–|–|_._000|_._027|_._069|_._600|_._002|
|||_±_.004|_±_.003|_±_.003|_±_.000||||_±_.000|_±_.003|_±_.005|_±_.012|_±_.001|
||Both genes unseen|_._022<sup>ns</sup><br>_±_.005|_._024<br>_±_.008|_._**036**<br>_±_.009|_._000<br>_±_.000|–|–|–|_._000<br>_±_.000|_._000<br>_±_.000|_._053<br>_±_.012|_._433<br>_±_.045|_._000<br>_±_.000|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._023<sup>ns</sup><br>_±_.004|_._028<br>_±_.005|_._025<br>_±_.004|_._004<br>_±_.001|_._013<br>_±_.002|_._013<br>_±_.003|_._**051**<br>_±_.006|_._005<br>_±_.001|_._010<br>_±_.002|_._018<br>_±_.003|_._129<br>_±_.012|_._000<br>_±_.000|
||Unseen pert.|_._015<sup>ns</sup><br>|_._**022**<br>|_._021<br>|_._002<br>|–|–|–|_._003<br>|_._009<br>|_._006<br>|_._116<br>|_._000<br>|
|**ne**|Unseen donor|_±_.003<br>_._018<sup>ns</sup>|_±_.004<br>_._019|_±_.004<br>_._019|_±_.001<br>_._003|_._012|_._006|_._**020**|_±_.001<br>_._004|_±_.002<br>_._009|_±_.001<br>_._017|_±_.011<br>_._101|_±_.000<br>_._000|
|**ki**||_±_004|_±_003|_±_004|_±_001|_±_002|_±_002|_±_005|_±_001|_±_002|_±_004|_±_011|_±_000|
|**to**|Unseen cell type|.<br>_._017<sup>ns</sup>|.<br>_._**022**|.<br>_._021|.<br>_._002|.<br>_._011|.<br>_._011|.<br>_._016|.<br>_._007|.<br>_._008|.<br>_._011|.<br>_._103|.<br>_._000|
|**y**||_±_.003|_±_.003|_±_.003|_±_.001|_±_.002|_±_.002|_±_.003|_±_.001|_±_.002|_±_.002|_±_.010|_±_.000|
|**C**<br>Dong PBMC|Unseen pert./cell|_._007<sup>ns</sup>|_._007|_._000|_._000|_._000|_._003|_._007|_._000|_._**285**|_._003|_._130|_._000|
|||_±_005|_±_005|_±_000|_±_000|_±_000|_±_003|_±_005|_±_000|_±_084|_±_003|_±_058|_±_000|
||Unseen pert.|.<br>_._016<sup>ns</sup><br>_±_006|.<br>_._006<br>_±_003|.<br>_._001<br>_±_001|.<br>_._022<br>_±_010|.<br>–|.<br>–|.<br>–|.<br>_._011<br>_±_006|.<br>_._**030**<br>_±_008|.<br>_._007<br>_±_003|.<br>_._128<br>_±_031|.<br>_._000<br>_±_000|
||Unseen donor|.<br>_._003<sup>ns</sup><br>_±_.002|.<br>_._002<br>_±_.001|.<br>_._000<br>_±_.000|.<br>_._012<br>_±_.008|_._001<br>_±_.001|_._002<br>_±_.001|_._002<br>_±_.001|.<br>_._002<br>_±_.002|.<br>_._**189**<br>_±_.042|.<br>_._006<br>_±_.002|.<br>_._166<br>_±_.046|.<br>_._000<br>_±_.000|
||Unseencellte|<sup>ns</sup>||||||||||||
||yp|_._004<br>|_._005<br>|_._007<br>|_._010<br>|_._002<br>|_._004<br>|_._004<br>|_._004<br>|_._**077**<br>|_._009<br>|_._072<br>|_._000<br>|
|||_±_.001|_±_.002|_±_.003|_±_.005|_±_.001|_±_.002|_±_.002|_±_.003|_±_.020|_±_.003|_±_.014|_±_.000|
|**l**<br>TISCH2|Withinstudy|**052**<sup>*</sup>|–|–|–|–|–|–|_·_|029|030|220|000|
|**ica**<br>||_._<br>_±_.006||||||||_._<br>_±_.004|_._<br>_±_.004|_._<br>_±_.012|_._<br>_±_.000|
|**lin**|Cross study|_._**025**<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._022<br>|_._003<br>|_._323<br>|_._000<br>|
|**C**||_±_.003||||||||_±_.003|_±_.001|_±_.019|_±_.000|



71 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.11** _|_ **DEG overlap, continued.** _𝑛_ = 100. 

|**Dataset**|**Split**|**CG**<br>|**TxPert **|**GEARS **|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist **|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**129**<sup>ns</sup><br>_±_.010|_._058<br>_±_.005|_·_|_·_|_._001<br>_±_.000|_._001<br>_±_.000|_._129<br>_±_.009|_._003<br>_±_.001|_._020<br>_±_.003|_._070<br>_±_.005|_._387<br>_±_.016|_._001<br>_±_.001|
||Unseen pert.|_._**139**<sup>***</sup><br>_±_.008|_._051<br>_±_.005|_·_|_·_|–|–|–|_._002<br>_±_.001|_._019<br>_±_.003|_._066<br>_±_.004|_._381<br>_±_.015|_._001<br>_±_.000|
||Unseen mechanism|_._**150**<sup>***</sup><br>_±_.009|_._046<br>_±_.004|_·_|_·_|–|–|–|_._003<br>_±_.001|_._013<br>_±_.002|_._062<br>_±_.004|_._383<br>_±_.015|_._000<br>_±_.000|
|**al**|Unseen cell line|_._092<sup>ns</sup><br>_±_.007|_._047<br>_±_.005|_·_|_·_|_._000<br>_±_.000|_._000<br>_±_.000|_._**094**<br>_±_.007|_._000<br>_±_.000|_._026<br>_±_.002|_._079<br>_±_.005|_._448<br>_±_.012|_._002<br>_±_.001|
|**ic**<br>EmeraldBa|Unseenpert/cell|<sup>**</sup>||||||||||||
|**m**<br>y|.|_._**039**<br>|_._011<br>|_·_|_·_|_._003<br>|_._003<br>|_._021<br>|_._008<br>|_._003<br>|_._026<br>|_._108<br>|_._000<br>|
|**e**||_±_.006|_±_.004|||_±_.001|_±_.001|_±_.005|_±_.002|_±_.001|_±_.004|_±_.013|_±_.000|
|**Ch**|Unseen pert.|_._**063**<sup>***</sup><br>_±_.006|_._030<br>_±_.005|_·_|_·_|–|–|–|_._004<br>_±_.001|_._010<br>_±_.002|_._030<br>_±_.003|_._196<br>_±_.014|_._000<br>_±_.000|
||Unseen mechanism|_._**020**<sup>*</sup><br>_±_.006|_._010<br>_±_.004|_·_|_·_|–|–|–|_._008<br>_±_.003|_._002<br>_±_.002|_._007<br>_±_.003|_._081<br>_±_.018|_._000<br>_±_.000|
||Unseen cell line|_._**050**<sup>***</sup><br>_±_.006|_._013<br>_±_.003|_·_|_·_|_._007<br>_±_.002|_._004<br>_±_.001|_._010<br>_±_.002|_._003<br>_±_.001|_._004<br>_±_.001|_._041<br>_±_.005|_._161<br>_±_.015|_._000<br>_±_.000|
|SciPlex|Unseen pert./cell|_._**040**<sup>***</sup><br>_±_.008|_._008<br>_±_.001|_·_|_·_|_._009<br>_±_.002|_._003<br>_±_.001|_._000<br>_±_.000|_._005<br>_±_.001|_._007<br>_±_.001|_._023<br>_±_.004|_._131<br>_±_.016|_._000<br>_±_.000|
||Unseen pert.|_._**026**<sup>*</sup><br>|_._003<br>|_·_|_·_|–|–|–|_._013<br>|_._004<br>|_._012<br>|_._107<br>|_._001<br>|
||Unseen mechanism|_±_.006<br>_._**033**<sup>ns</sup><br>_±_.013|_±_.001<br>_._002<br>_±_.001|_·_|_·_|–|–|–|_±_.004<br>_._007<br>_±_.003|_±_.001<br>_._003<br>_±_.001|_±_.003<br>_._008<br>_±_.005|_±_.015<br>_._116<br>_±_.036|_±_.000<br>_._000<br>_±_.000|
|L1000|Unseen pert./cell|_._040<sup>ns</sup><br>_±_.004|_._034<br>_±_.003|_·_|_·_|_·_|_·_|_._**045**<br>_±_.004|_._004<br>_±_.002|_._003<br>_±_.001|_._042<br>_±_.004|_._140<br>_±_.009|_._000<br>_±_.000|
||Unseen pert.|_._**059**<sup>***</sup><br>_±_.005|_._035<br>_±_.003|_·_|_·_|–|–|–|_._012<br>_±_.003|_._006<br>_±_.002|_._043<br>_±_.004|_._231<br>_±_.011|_._000<br>_±_.000|
||Unseen cell line|_._**015**<sup>**</sup><br>_±_.004|_._009<br>_±_.002|_·_|_·_|_·_|_·_|_._014<br>_±_.004|_._002<br>_±_.002|_._000<br>_±_.000|_._013<br>_±_.003|_._025<br>_±_.006|_._000<br>_±_.000|
|Nadig/Repl.|HepG2<br>|_._**058**<sup>***</sup><br>_±_.006<br>|_._018<br>_±_.002<br>|_._020<br>_±_.002<br>|_._000<br>_±_.000<br>|–|–|–|_._000<br>_±_.000<br>|_._015<br>_±_.002<br>|_._082<br>_±_.006<br>|_._607<br>_±_.015<br>|_._008<br>_±_.001<br>|
||Jurkat|_._**028**<sup>ns</sup>|_._012|_._009|_._001|–|–|–|_._000|_._021|_._036|_._561|_._006|
|||_±_.003|_±_.002|_±_.001|_±_.000||||_±_.000|_±_.002|_±_.004|_±_.017|_±_.001|
|**tic**|K562|_._**037**<sup>*</sup>|_._017|_._022|_._000|–|–|–|_._000|_._026|_._081|_._627|_._005|
|**e**||_±_.004|_±_.002|_±_.002|_±_.000||||_±_.000|_±_.002|_±_.007|_±_.009|_±_.001|
|**en**|RPE1|_._**037**<sup>***</sup>|_._010|_._015|_._000|–|–|–|_._000|_._020|_._057|_._573|_._012|
|**G**||_±_.004|_±_.001|_±_.002|_±_.000||||_±_.000|_±_.001|_±_.006|_±_.013|_±_.001|
|VCC|Unseen gene KD|_._**060**<sup>***</sup>|_._006|_._047|_._000|–|–|–|_._000|_._013|_._067|_._468|_._002|
|||_±_.004|_±_.001|_±_.003|_±_.000||||_±_.000|_±_.002|_±_.005|_±_.012|_±_.001|
|Norman|Both genes seen|_._031<sup>ns</sup><br>_±_.006|_._035<br>_±_.007|_._**037**<br>_±_.007|_._000<br>_±_.000|–|–|–|_._000<br>_±_.000|_._013<br>_±_.003|_._072<br>_±_.013|_._424<br>_±_.031|_._000<br>_±_.000|
||One gene seen|_._**047**<sup>ns</sup><br>|_._027<br>|_._047<br>|_._000<br>|–|–|–|_._000<br>|_._031<br>|_._078<br>|_._589<br>|_._002<br>|
|||_±_.004|_±_.002|_±_.004|_±_.000||||_±_.000|_±_.002|_±_.006|_±_.011|_±_.001|
||Both genes unseen|_._016<sup>ns</sup><br>_±_.005|_._**044**<br>_±_.018|_._040<br>_±_.011|_._000<br>_±_.000|–|–|–|_._000<br>_±_.000|_._002<br>_±_.001|_._066<br>_±_.018|_._452<br>_±_.057|_._000<br>_±_.000|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._022<sup>ns</sup><br>_±_.004|_._029<br>_±_.006|_._025<br>_±_.005|_._004<br>_±_.001|_._013<br>_±_.002|_._014<br>_±_.003|_._**046**<br>_±_.006|_._007<br>_±_.001|_._010<br>_±_.002|_._018<br>_±_.003|_._114<br>_±_.011|_._000<br>_±_.000|
||Unseen pert.|_._015<sup>ns</sup><br>|_._**022**<br>|_._018<br>|_._004<br>|–|–|–|_._005<br>|_._008<br>|_._007<br>|_._100<br>|_._000<br>|
|**ine**|Unseen donor|_±_.003<br>_._018<sup>ns</sup>|_±_.004<br>_._018|_±_.003<br>_._018|_±_.001<br>_._004|_._014|_._008|_._**018**|_±_.001<br>_._007|_±_.001<br>_._009|_±_.001<br>_._016|_±_.010<br>_._100|_±_.000<br>_._000|
|**k**||_±_004|_±_003|_±_003|_±_001|_±_002|_±_002|_±_004|_±_001|_±_002|_±_004|_±_013|_±_000|
|**to**|Unseen cell type|.<br>_._016<sup>ns</sup>|.<br>_._**019**|.<br>_._017|.<br>_._003|.<br>_._015|.<br>_._011|.<br>_._013|.<br>_._008|.<br>_._009|.<br>_._011|.<br>_._084|.<br>_._000|
|**y**||_±_.003|_±_.003|_±_.003|_±_.001|_±_.002|_±_.002|_±_.002|_±_.001|_±_.002|_±_.002|_±_.009|_±_.000|
|**C**<br>Dong PBMC|Unseen pert./cell|_._004<sup>ns</sup>|_._004|_._000|_._005|_._001|_._003|_._004|_._013|_._**240**|_._001|_._169|_._000|
|||_±_.003|_±_.003|_±_.000|_±_.005|_±_.001|_±_.003|_±_.003|_±_.006|_±_.073|_±_.001|_±_.067|_±_.000|
||Unseen pert.|_._011<sup>ns</sup><br>_±_004|_._005<br>_±_001|_._001<br>_±_001|_._**043**<br>_±_015|–|–|–|_._018<br>_±_006|_._037<br>_±_008|_._006<br>_±_002|_._141<br>_±_030|_._000<br>_±_000|
||Unseen donor|.<br>_._002<sup>ns</sup><br>_±_.001|.<br>_._003<br>_±_.002|.<br>_._000<br>_±_.000|.<br>_._072<br>_±_.026|_._002<br>_±_.001|_._004<br>_±_.002|_._003<br>_±_.001|.<br>_._013<br>_±_.003|.<br>_._**164**<br>_±_.032|.<br>_._006<br>_±_.001|.<br>_._194<br>_±_.039|.<br>_._000<br>_±_.000|
||Unseencellte|4<sup>ns</sup>|||22||7|||||12||
||yp|_._00<br>|_._006<br>|_._005<br>|_._0<br>|_._003<br>|_._00<br>|_._003<br>|_._008<br>|_._**099**<br>|_._006<br>|_._5<br>|_._000<br>|
|||_±_.001|_±_.002|_±_.002|_±_.009|_±_.001|_±_.002|_±_.001|_±_.003|_±_.022|_±_.002|_±_.022|_±_.000|
|**ical**<br>TISCH2|Within study|_._**046**<sup>*</sup><br>_±_.005|–|–|–|–|–|–|_·_|_._026<br>_±_.004|_._026<br>_±_.004|_._213<br>_±_.012|_._000<br>_±_.000|
|**lin**|Cross study|_._**024**<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._023<br>|_._004<br>|_._314<br>|_._000<br>|
|**C**||_±_.003||||||||_±_.003|_±_.001|_±_.018|_±_.000|



72 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.11** _|_ **DEG overlap, continued.** _𝑛_ = 200. 

|**Dataset**|**Split**|**CG**<br>|**TxPert **|**GEARS **|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**109**<sup>ns</sup><br>_±_.010|_._055<br>_±_.005|_·_|_·_|_._003<br>_±_.001|_._007<br>_±_.001|_._105<br>_±_.009|_._012<br>_±_.002|_._034<br>_±_.004|_._072<br>_±_.006|_._345<br>_±_.012|_._001<br>_±_.000|
||Unseen pert.|_._**108**<sup>***</sup><br>_±_.007<br><sup>***</sup>|_._048<br>_±_.004|_·_|_·_|–|–|–|_._009<br>_±_.001|_._033<br>_±_.004|_._071<br>_±_.004|_._347<br>_±_.012|_._001<br>_±_.000|
||Unseen mechanism|_._**114**<br>_±_.007|_._046<br>_±_.003|_·_|_·_|–|–|–|_._015<br>_±_.001|_._028<br>_±_.002|_._074<br>_±_.004|_._377<br>_±_.012|_._000<br>_±_.000|
|**l**|Unseen cell line|_._**078**<sup>ns</sup><br>|_._040<br>|_·_|_·_|_._001<br>|_._003<br>|_._076<br>|_._004<br>|_._031<br>|_._077<br>|_._406<br>|_._002<br>|
|**a**||_±_.007|_±_.004|||_±_.000|_±_.001|_±_.007|_±_.001|_±_.002|_±_.005|_±_.011|_±_.000|
|**mic**<br>EmeraldBay|Unseen pert./cell|_._**036**<sup>***</sup>|_._011|_·_|_·_|_._004|_._004|_._019|_._012|_._003|_._024|_._112|_._000|
|**e**||_±_.005|_±_.005|||_±_.001|_±_.001|_±_.005|_±_.003|_±_.001|_±_.005|_±_.015|_±_.000|
|**Ch**|Unseen pert.|_._**061**<sup>***</sup><br>_±_.006|_._028<br>_±_.004|_·_|_·_|–|–|–|_._007<br>_±_.002|_._012<br>_±_.001|_._040<br>_±_.004|_._200<br>_±_.015|_._000<br>_±_.000|
||Unseen mechanism|_._**024**<sup>ns</sup><br>_±_.007|_._009<br>_±_.004|_·_|_·_|–|–|–|_._010<br>_±_.003|_._003<br>_±_.002|_._010<br>_±_.003|_._087<br>_±_.019|_._000<br>_±_.000|
||Unseen cell line|_._**044**<sup>***</sup><br>|_._009<br>|_·_|_·_|_._009<br>|_._008<br>|_._010<br>|_._008<br>|_._005<br>|_._038<br>|_._154<br>|_._000<br>|
|||_±_.005|_±_.002|||_±_.002|_±_.002|_±_.002|_±_.001|_±_.001|_±_.005|_±_.014|_±_.000|
|SciPlex|Unseen pert./cell|_._**034**<sup>ns</sup><br>_±_.006|_._009<br>_±_.002|_·_|_·_|_._020<br>_±_.003|_._010<br>_±_.002|_._000<br>_±_.000|_._012<br>_±_.002|_._010<br>_±_.001|_._023<br>_±_.004|_._133<br>_±_.017|_._000<br>_±_.000|
||Unseen pert.|_._**024**<sup>ns</sup><br>|_._005<br>|_·_|_·_|–|–|–|_._019<br>|_._007<br>|_._016<br>|_._107<br>|_._000<br>|
||Unseen mechanism|_±_.005<br>_._**032**<sup>ns</sup>|_±_.002<br>_._002|_·_|_·_|–|–|–|_±_.004<br>_._015|_±_.001<br>_._006|_±_.003<br>_._008|_±_.015<br>_._119|_±_.000<br>_._000|
|||_±_.012|_±_.002||||||_±_.006|_±_.003|_±_.004|_±_.036|_±_.000|
|L1000|Unseen pert./cell|_._041<sup>ns</sup><br>_±_.004|_._034<br>_±_.003|_·_|_·_|_·_|_·_|_._**047**<br>_±_.004|_._005<br>_±_.002|_._004<br>_±_.001|_._044<br>_±_.004|_._141<br>_±_.009|_._000<br>_±_.000|
||Unseen pert.|_._**060**<sup>***</sup><br>_±_005|_._037<br>_±_003|_·_|_·_|–|–|–|_._014<br>_±_003|_._007<br>_±_002|_._044<br>_±_004|_._233<br>_±_011|_._000<br>_±_000|
||Unseen cell line|.<br>_._**015**<sup>ns</sup>|.<br>_._009|_·_|_·_|_·_|_·_|_._015|.<br>_._002|.<br>_._000|.<br>_._013|.<br>_._025|.<br>_._000|
|||_±_.004|_±_.003|||||_±_.004|_±_.002|_±_.000|_±_.004|_±_.006|_±_.000|
|Nadig/Repl.|HepG2|_._**052**<sup>***</sup><br>_±_005|_._018<br>_±_002|_._019<br>_±_002|_._000<br>_±_000|–|–|–|_._002<br>_±_001|_._016<br>_±_001|_._066<br>_±_006|_._604<br>_±_012|_._007<br>_±_001|
||Jurkat|.<br>_._**024**<sup>ns</sup><br>_±_.002|.<br>_._012<br>_±_.001|.<br>_._011<br>_±_.001|.<br>_._003<br>_±_.001|–|–|–|.<br>_._005<br>_±_.001|.<br>_._022<br>_±_.002|.<br>_._033<br>_±_.003|.<br>_._452<br>_±_.018|.<br>_._004<br>_±_.001|
|**ic**|K562|**036**<sup>ns</sup>|018|024|001|–|–|–|000|031|063|582|004|
|**et**||_._<br>_±_.003|_._<br>_±_.002|_._<br>_±_.002|_._<br>_±_.000||||_._<br>_±_.000|_._<br>_±_.002|_._<br>_±_.005|_._<br>_±_.011|_._<br>_±_.001|
|**en**|RPE1|**037**<sup>***</sup>|011|014|001|–|–|–|003|021|046|561|008|
|**G**||_._<br>_±_.004|_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.001||||_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.005|_._<br>_±_.011|_._<br>_±_.001|
|VCC|Unseen gene KD|**053**<sup>***</sup>|016|045|002|–|–|–|002|009|055|385|001|
|||_._<br>_±_.004|_._<br>_±_.001|_._<br>_±_.003|_._<br>_±_.000||||_._<br>_±_.000|_._<br>_±_.001|_._<br>_±_.004|_._<br>_±_.014|_._<br>_±_.000|
|Norman|Both genes seen|_._026<sup>ns</sup>|_._023|_._**034**|_._005|–|–|–|_._003|_._011|_._076|_._446|_._000|
|||_±_.006|_±_.004|_±_.006|_±_.001||||_±_.001|_±_.002|_±_.013|_±_.023|_±_.000|
||One gene seen|_._040<sup>ns</sup>|_._024|_._**042**|_._003|–|–|–|_._001|_._021|_._078|_._522|_._002|
|||_±_.003|_±_.002|_±_.003|_±_.000||||_±_.000|_±_.001|_±_.007|_±_.014|_±_.000|
||Both genes unseen|_._013<sup>ns</sup>|_._**034**|_._033|_._008|–|–|–|_._002|_._006|_._048|_._459|_._000|
|||_±_.004|_±_.014|_±_.010|_±_.003||||_±_.001|_±_.002|_±_.014|_±_.045|_±_.000|
|ParsePBMC|<sup>Unseen pert./cell</sup>|_._022<sup>ns</sup>|_._027|_._023|_._005|_._014|_._016|_._**039**|_._011|_._011|_._018|_._117|_._000|
|||_±_.004|_±_.005|_±_.004|_±_.001|_±_.002|_±_.003|_±_.005|_±_.002|_±_.001|_±_.003|_±_.012|_±_.000|
||Unseen pert.|019<sup>ns</sup>|**021**|016|005|–|–|–|008|008|010|102|000|
|||_._<br>_±_003|_._<br>_±_004|_._<br>_±_003|_._<br>_±_001||||_._<br>_±_001|_._<br>_±_002|_._<br>_±_002|_._<br>_±_011|_._<br>_±_000|
|**ine**|Unseen donor|.<br>_._016<sup>ns</sup>|.<br>_._**018**|.<br>_._015|.<br>_._005|_._013|_._011|_._016|.<br>_._009|.<br>_._010|.<br>_._014|.<br>_._102|.<br>_._000|
|**k**||_±_.003|_±_.003|_±_.003|_±_.001|_±_.002|_±_.002|_±_.003|_±_.001|_±_.002|_±_.003|_±_.013|_±_.000|
|**yto**|Unseen cell type|_._013<sup>ns</sup>|_._**018**|_._013|_._003|_._014|_._011|_._011|_._009|_._009|_._009|_._082|_._000|
|**C**||_±_.003|_±_.003|_±_.002|_±_.001|_±_.002|_±_.002|_±_.002|_±_.001|_±_.002|_±_.002|_±_.009|_±_.000|
|Dong PBMC|Unseen pert./cell|_._002<sup>ns</sup>|_._002|_._000|_._156|_._002|_._002|_._002|_._020|_._**201**|_._001|_._165|_._000|
|||_±_.001|_±_.001|_±_.000|_±_.066|_±_.001|_±_.001|_±_.001|_±_.009|_±_.065|_±_.001|_±_.063|_±_.000|
||Unseen pert.|_._006<sup>ns</sup><br>_±_.002|_._003<br>_±_.001|_._001<br>_±_.001|_._**119**<br>_±_.030|–|–|–|_._023<br>_±_.006|_._050<br>_±_.013|_._005<br>_±_.002|_._157<br>_±_.033|_._000<br>_±_.000|
||Unseen donor|_._002<sup>ns</sup><br>_±_.001|_._002<br>_±_.001|_._000<br>_±_.000|_._**241**<br>_±_.037|_._003<br>_±_.001|_._004<br>_±_.002|_._002<br>_±_.001|_._024<br>_±_.005|_._157<br>_±_.028|_._004<br>_±_.001|_._203<br>_±_.039|_._000<br>_±_.000|
||Unseencellte|002<sup>ns</sup>|005|004|074|006|007|002|023|**100**|004|167|000|
||yp|_._<br>_±_.001|_._<br>_±_.002|_._<br>_±_.001|_._<br>_±_.022|_._<br>_±_.001|_._<br>_±_.002|_._<br>_±_.001|_._<br>_±_.005|_._<br>_±_.019|_._<br>_±_.001|_._<br>_±_.026|_._<br>_±_.000|
|**l**<br>TISCH2|Withinstudy|**039**<sup>**</sup>|–|–|–|–|–|–|_·_|025|024|210|000|
|**ica**<br>||_._<br>_±_.005||||||||_._<br>_±_.003|_._<br>_±_.004|_._<br>_±_.011|_._<br>_±_.000|
|**lin**|Cross study|_._023<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._**027**<br>|_._006<br>|_._300<br>|_._000<br>|
|**C**||_±_.003||||||||_±_.003|_±_.001|_±_.017|_±_.000|



73 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.11** _|_ **DEG overlap, continued.** _𝑛_ = 500. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS **|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**076**<sup>***</sup><br>_±_.009|_._043<br>_±_.005|_·_|_·_|_._024<br>_±_.002|_._037<br>_±_.002|_._070<br>_±_.008|_._051<br>_±_.003|_._062<br>_±_.005|_._058<br>_±_.007|_._377<br>_±_.011|_._000<br>_±_.000|
||Unseen pert.|_._**063**<sup>ns</sup>|_._036|_·_|_·_|–|–|–|_._048|_._062|_._054|_._387|_._000|
|||_±_.004|_±_.002||||||_±_.003|_±_.006|_±_.004|_±_.008|_±_.000|
||Unseen mechanism|_._**066**<sup>ns</sup><br>_±_.005|_._036<br>_±_.002|_·_|_·_|–|–|–|_._065<br>_±_.003|_._065<br>_±_.005|_._057<br>_±_.004|_._437<br>_±_.010|_._000<br>_±_.000|
|**l**|Unseen cell line|_._**065**<sup>ns</sup><br>|_._033<br>|_·_|_·_|_._013<br>|_._027<br>|_._053<br>|_._038<br>|_._056<br>|_._060<br>|_._418<br>|_._001<br>|
|**a**<br>||_±_.004|_±_.003|||_±_.001|_±_.002|_±_.004|_±_.003|_±_.003|_±_.004|_±_.010|_±_.000|
|**ic**<br>EmeraldBay|Unseen pert./cell|_._**031**<sup>***</sup><br>|_._009<br>|_·_|_·_|_._004<br>|_._005<br>|_._017<br>|_._016<br>|_._004<br>|_._021<br>|_._115<br>|_._000<br>|
|**m**||_±_.005|_±_.003|||_±_.001|_±_.001|_±_.004|_±_.004|_±_.001|_±_.004|_±_.015|_±_.000|
|**Che**|Unseen pert.|_._**054**<sup>***</sup><br>_±_.006|_._022<br>_±_.004|_·_|_·_|–|–|–|_._013<br>_±_.002|_._018<br>_±_.002|_._036<br>_±_.004|_._222<br>_±_.017|_._000<br>_±_.000|
||Unseenmechanism|**023**<sup>ns</sup>|009|_·_|_·_|–|–|–|012|004|011|092|000|
|||_._<br>_±_.006|_._<br>_±_.004||||||_._<br>_±_.004|_._<br>_±_.002|_._<br>_±_.003|_._<br>_±_.023|_._<br>_±_.000|
||Unseen cell line|_._**032**<sup>*</sup><br>_±_.004|_._007<br>_±_.002|_·_|_·_|_._010<br>_±_.002|_._011<br>_±_.002|_._011<br>_±_.003|_._020<br>_±_.003|_._009<br>_±_.002|_._030<br>_±_.004|_._161<br>_±_.014|_._000<br>_±_.000|
|SciPlex|Unseen pert./cell|_._026<sup>ns</sup><br>_±_.004|_._008<br>_±_.002|_·_|_·_|_._**029**<br>_±_.004|_._015<br>_±_.002|_._001<br>_±_.001|_._019<br>_±_.003|_._015<br>_±_.002|_._021<br>_±_.004|_._143<br>_±_.018|_._000<br>_±_.000|
||Unseen pert.|022<sup>ns</sup>|005|_·_|_·_|–|–|–|**029**|015|016|112|000|
|||_._<br>_±_004|_._<br>_±_001||||||_._<br>_±_005|_._<br>_±_003|_._<br>_±_004|_._<br>_±_015|_._<br>_±_000|
||Unseen mechanism|.<br>_._**031**<sup>ns</sup>|.<br>_._003|_·_|_·_|–|–|–|.<br>_._025|.<br>_._010|.<br>_._010|.<br>_._128|.<br>_._000|
|||_±_.012|_±_.002||||||_±_.009|_±_.004|_±_.005|_±_.039|_±_.000|
|L1000|Unseen pert./cell|_._043<sup>ns</sup><br>_±_.004|_._036<br>_±_.003|_·_|_·_|_·_|_·_|_._**049**<br>_±_.004|_._018<br>_±_.002|_._006<br>_±_.001|_._047<br>_±_.004|_._144<br>_±_.009|_._000<br>_±_.000|
||Unseen pert.|_._**064**<sup>***</sup>|_._042|_·_|_·_|–|–|–|_._037|_._009|_._046|_._238|_._000|
|||_±_005|_±_003||||||_±_004|_±_002|_±_004|_±_011|_±_000|
||Unseen cell line|.<br>_._**016**<sup>ns</sup>|.<br>_._010|_·_|_·_|_·_|_·_|_._016|.<br>_._006|.<br>_._000|.<br>_._014|.<br>_._025|.<br>_._000|
|||_±_.004|_±_.003|||||_±_.004|_±_.002|_±_.000|_±_.004|_±_.006|_±_.000|
|Nadig/Repl.|HepG2<br>|_._**040**<sup>ns</sup><br>_±_.004<br><sup>ns</sup>|_._018<br>_±_.002<br>|_._019<br>_±_.002<br>|_._011<br>_±_.001<br>|–|–|–|_._030<br>_±_.002<br>|_._019<br>_±_.001<br>|_._043<br>_±_.004<br>|_._576<br>_±_.012<br>|_._003<br>_±_.000<br>|
||Jurkat|_._020<br>|_._013<br>|_._011<br>|_._**061**<br>|–|–|–|_._047<br>|_._058<br>|_._025<br>|_._399<br>|_._002<br>|
|**tic**|K562|_±_.002<br>_._**033**<sup>ns</sup><br>|_±_.001<br>_._018<br>|_±_.001<br>_._019<br>|_±_.008<br>_._008<br>|–|–|–|_±_.003<br>_._017<br>|_±_.005<br>_._026<br>|_±_.002<br>_._044<br>|_±_.016<br>_._507<br>|_±_.000<br>_._002<br>|
|**ne**|RPE1|_±_.002<br>_._028<sup>ns</sup>|_±_.001<br>_._011|_±_.002<br>_._012|_±_.001<br>_._023|–|–|–|_±_.002<br>_._**045**|_±_.001<br>_._024|_±_.003<br>_._030|_±_.011<br>_._537|_±_.000<br>_._003|
|**Ge**||_±_.003|_±_.001|_±_.001|_±_.002||||_±_.002|_±_.002|_±_.003|_±_.011|_±_.000|
|VCC|Unseen gene KD|_._**047**<sup>***</sup>|_._030|_._038|_._017|–|–|–|_._012|_._016|_._043|_._410|_._001|
|||_±_.003|_±_.002|_±_.002|_±_.002||||_±_.001|_±_.001|_±_.002|_±_.016|_±_.000|
|Norman|Both genes seen|_._**028**<sup>ns</sup><br>_±_.006|_._013<br>_±_.003|_._026<br>_±_.005|_._015<br>_±_.002|–|–|–|_._026<br>_±_.005|_._022<br>_±_.003|_._085<br>_±_.016|_._520<br>_±_.024|_._000<br>_±_.000|
||One gene seen|_._031<sup>ns</sup>|_._017|_._**032**|_._024|–|–|–|_._026|_._029|_._070|_._480|_._001|
|||_±_.002|_±_.001|_±_.002|_±_.004||||_±_.003|_±_.002|_±_.007|_±_.013|_±_.000|
||Both genes unseen|_._013<sup>ns</sup>|_._020|_._026|_._056|–|–|–|_._**068**|_._030|_._030|_._483|_._000|
|||_±_.004|_±_.009|_±_.009|_±_.013||||_±_.014|_±_.005|_±_.010|_±_.047|_±_.000|
|Parse PBMC|<sup>Unseen pert./cell</sup><br>|_._019<sup>ns</sup><br>_±_.004|_._021<br>_±_.004|_._019<br>_±_.004|_._009<br>_±_.001|_._013<br>_±_.002|_._017<br>_±_.003|_._**029**<br>_±_.004|_._015<br>_±_.002|_._016<br>_±_.002|_._018<br>_±_.003|_._144<br>_±_.016|_._000<br>_±_.000|
||Unseen pert.|_._**017**<sup>ns</sup><br>_±_003|_._017<br>_±_003|_._013<br>_±_002|_._008<br>_±_001|–|–|–|_._013<br>_±_002|_._010<br>_±_002|_._011<br>_±_002|_._115<br>_±_013|_._000<br>_±_000|
|**ine**|Unseen donor|.<br>_._012<sup>ns</sup>|.<br>_._**015**|.<br>_._012|.<br>_._009|_._012|_._010|_._012|.<br>_._013|.<br>_._013|.<br>_._012|.<br>_._116|.<br>_._000|
|**k**||_±_.002|_±_.003|_±_.002|_±_.001|_±_.002|_±_.002|_±_.002|_±_.002|_±_.003|_±_.002|_±_.015|_±_.000|
|**yto**|Unseen cell type|_._012<sup>ns</sup>|_._**014**|_._011|_._005|_._012|_._010|_._009|_._010|_._011|_._008|_._097|_._000|
|**C**||_±_.002|_±_.002|_±_.002|_±_.001|_±_.002|_±_.002|_±_.002|_±_.001|_±_.002|_±_.002|_±_.011|_±_.000|
|Dong PBMC|Unseen pert./cell|_._002<sup>ns</sup>|_._002|_._000|_._**206**|_._002|_._002|_._002|_._021|_._189|_._002|_._165|_._000|
|||_±_.001|_±_.001|_±_.000|_±_.079|_±_.001|_±_.001|_±_.001|_±_.009|_±_.063|_±_.001|_±_.064|_±_.000|
||Unseen pert.|_._004<sup>ns</sup><br>_±_.001|_._003<br>_±_.001|_._001<br>_±_.000|_._**140**<br>_±_.032|–|–|–|_._028<br>_±_.007|_._057<br>_±_.014|_._004<br>_±_.001|_._171<br>_±_.037|_._000<br>_±_.000|
||Unseen donor|_._002<sup>ns</sup><br>_±_.001|_._002<br>_±_.001|_._000<br>_±_.000|_._**274**<br>_±_.037|_._003<br>_±_.001|_._003<br>_±_.001|_._002<br>_±_.001|_._026<br>_±_.005|_._158<br>_±_.028|_._004<br>_±_.001|_._200<br>_±_.039|_._000<br>_±_.000|
||Unseencellte|002<sup>ns</sup>|003|003|**243**|009|008|002|041|104|003|174|000|
||yp|_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.036|_._<br>_±_.002|_._<br>_±_.002|_._<br>_±_.001|_._<br>_±_.006|_._<br>_±_.017|_._<br>_±_.001|_._<br>_±_.027|_._<br>_±_.000|
|**l**<br>TISCH2|Withinstudy|**028**<sup>ns</sup>|–|–|–|–|–|–|_·_|026|019|215|000|
|**ica**<br>||_._<br>_±_.004||||||||_._<br>_±_.003|_._<br>_±_.003|_._<br>_±_.011|_._<br>_±_.000|
|**lin**|Cross study|_._020<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._**031**<br>|_._008<br>|_._293<br>|_._000<br>|
|**C**||_±_.003||||||||_±_.003|_±_.001|_±_.016|_±_.000|



74 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.11** _|_ **DEG overlap, continued.** _𝑛_ = _𝑁_ . 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS **|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._097<sup>ns</sup><br>_±_.011|_._061<br>_±_.010|_·_|_·_|_._165<br>_±_.013|_._159<br>_±_.013|_._130<br>_±_.014|_._138<br>_±_.013|_._**228**<br>_±_.011|_._145<br>_±_.014|_._589<br>_±_.018|_._000<br>_±_.000|
||Unseen pert.|_._142<sup>ns</sup>|_._069|_·_|_·_|–|–|–|_._170|_._**269**|_._101|_._659|_._000|
|||_±_.012|_±_.008||||||_±_.012|_±_.009|_±_.010|_±_.013|_±_.000|
||Unseen mechanism|_._154<sup>ns</sup><br>|_._068<br>|_·_|_·_|–|–|–|_._187<br>|_._**255**<br>|_._105<br>|_._691<br>|_._000<br>|
|||_±_.011|_±_.006||||||_±_.011|_±_.009|_±_.009|_±_.012|_±_.000|
|**l**|Unseen cell line|_._245<sup>ns</sup><br>|_._105<br>|_·_|_·_|_._208<br>|_._208<br>|_._261<br>|_._186<br>|_._**308**<br>|_._227<br>|_._674<br>|_._000<br>|
|**a**<br>||_±_.014|_±_.009|||_±_.012|_±_.013|_±_.015|_±_.013|_±_.009|_±_.014|_±_.013|_±_.000|
|**ic**<br>EmeraldBay|Unseen pert./cell|_._**028**<sup>ns</sup><br>|_._007<br>|_·_|_·_|_._005<br>|_._007<br>|_._016<br>|_._018<br>|_._007<br>|_._019<br>|_._117<br>|_._000<br>|
|**m**||_±_.004|_±_.002|||_±_.002|_±_.002|_±_.003|_±_.004|_±_.003|_±_.003|_±_.015|_±_.000|
|**he**|Unseen pert.|_._043<sup>ns</sup><br>|_._014<br>|_·_|_·_|–|–|–|_._**064**<br>|_._041<br>|_._031<br>|_._264<br>|_._000<br>|
|**C**|Unseenmechanism|_±_.004<br>020<sup>ns</sup>|_±_.002<br>007|_·_|_·_|–|–|–|_±_.011<br>**023**|_±_.006<br>011|_±_.004<br>010|_±_.023<br>099|_±_.000<br>000|
|||_._<br>_±_006|_._<br>_±_003||||||_._<br>_±_011|_._<br>_±_008|_._<br>_±_00|_._<br>_±_027|_._<br>_±_000|
||Unseen cell line|.<br>_._026<sup>ns</sup>|.<br>_._006|_·_|_·_|_._010|_._011|_._020|.<br>_._**026**|.<br>_._014|.<br>_._025|.<br>_._176|.<br>_._000|
|||_±_.003|_±_.001|||_±_.002|_±_.002|_±_.006|_±_.004|_±_.003|_±_.003|_±_.016|_±_.000|
|SciPlex|Unseen pert./cell|_._023<sup>ns</sup>|_._008|_·_|_·_|_._**055**|_._032|_._002|_._038|_._032|_._024|_._152|_._000|
|||_±_.004|_±_.002|||_±_.007|_±_.006|_±_.002|_±_.006|_±_.005|_±_.006|_±_.019|_±_.000|
||Unseen pert.|_._020<sup>ns</sup><br>_±_.004|_._006<br>_±_.002|_·_|_·_|–|–|–|_._**040**<br>_±_.007|_._027<br>_±_.005|_._014<br>_±_.003|_._119<br>_±_.017|_._000<br>_±_.000|
||Unseen mechanism|_._029<sup>ns</sup><br>_±_.012|_._002<br>_±_.001|_·_|_·_|–|–|–|_._**033**<br>_±_.013|_._022<br>_±_.013|_._008<br>_±_.003|_._131<br>_±_.042|_._000<br>_±_.000|
|L1000|Unseen pert./cell|_._049<sup>ns</sup><br>_±_.005|_._**081**<br>_±_.006|_·_|_·_|_·_|_·_|_._078<br>_±_.006|_._074<br>_±_.006|_._007<br>_±_.001|_._069<br>_±_.006|_._157<br>_±_.010|_._000<br>_±_.000|
||Unseen pert.|_._106<sup>ns</sup>|_._**152**|_·_|_·_|–|–|–|_._142|_._013|_._085|_._256|_._000|
|||_±_.007|_±_.008||||||_±_.008|_±_.002|_±_.006|_±_.012|_±_.000|
||Unseen cell line|_._**025**<sup>ns</sup><br>_±_.005|_._023<br>_±_.005|_·_|_·_|_·_|_·_|_._025<br>_±_.005|_._023<br>_±_.005|_._000<br>_±_.000|_._024<br>_±_.005|_._026<br>_±_.006|_._000<br>_±_.000|
|Nadig/Repl.|HepG2|_._027<sup>ns</sup><br>_±_.003|_._016<br>_±_.002|_._016<br>_±_.002|_._**318**<br>_±_.008|–|–|–|_._137<br>_±_.005|_._088<br>_±_.005|_._027<br>_±_.003|_._566<br>_±_.012|_._001<br>_±_.000|
||Jurkat|_._016<sup>ns</sup><br>_±_.001|_._012<br>_±_.001|_._012<br>_±_.001|_._**292**<br>_±_.009|–|–|–|_._081<br>_±_.004|_._176<br>_±_.007|_._019<br>_±_.002|_._412<br>_±_.015|_._001<br>_±_.000|
|**ic**|K562|_._025<sup>ns</sup>|_._018|_._017|_._**317**|–|–|–|_._111|_._138|_._025|_._521|_._001|
|**et**||_±_002|_±_001|_±_001|_±_010||||_±_006|_±_004|_±_002|_±_012|_±_000|
|**en**|RPE1|.<br>_._020<sup>ns</sup>|.<br>_._013|.<br>_._011|.<br>_._**336**|–|–|–|.<br>_._147|.<br>_._124|.<br>_._020|.<br>_._529|.<br>_._001|
|**G**||_±_.003|_±_.002|_±_.001|_±_.008||||_±_.006|_±_.004|_±_.003|_±_.012|_±_.000|
|VCC|Unseen gene KD|_._104<sup>ns</sup>|_._081|_._068|_._**283**|–|–|–|_._153|_._083|_._093|_._524|_._000|
|||_±_.011|_±_.012|_±_.007|_±_.022||||_±_.014|_±_.005|_±_.010|_±_.024|_±_.000|
|Norman|Both genes seen|_._065|_._007|_._016|_._**411**|–|–|–|_._227|_._188|_._121|_._586|_._000|
|||_±_.018|_±_.002|_±_.003|_±_.018||||_±_.014|_±_.009|_±_.020|_±_.027|_±_.000|
||One gene seen|_._028|_._011|_._026|_._**350**|–|–|–|_._186|_._143|_._073|_._512|_._000|
|||_±_.003|_±_.001|_±_.002|_±_.014||||_±_.008|_±_.005|_±_.007|_±_.015|_±_.000|
||Both genes unseen|_._013<br>_±_.005|_._016<br>_±_.010|_._021<br>_±_.009|_._**364**<br>_±_.035|–|–|–|_._177<br>_±_.021|_._118<br>_±_.011|_._022<br>_±_.011|_._537<br>_±_.050|_._000<br>_±_.000|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._017<sup>ns</sup><br>_±_.003|_._021<br>_±_.004|_._017<br>_±_.003|_._014<br>_±_.002|_._018<br>_±_.004|_._027<br>_±_.006|_._029<br>_±_.005|_._035<br>_±_.009|_._**036**<br>_±_.007|_._020<br>_±_.005|_._169<br>_±_.020|_._000<br>_±_.000|
|**e**|Unseen pert.|_._016<sup>ns</sup><br>_±_.003|_._016<br>_±_.003|_._012<br>_±_.002|_._013<br>_±_.002|–|–|–|_._**024**<br>_±_.006|_._024<br>_±_.006|_._010<br>_±_.002|_._131<br>_±_.017|_._000<br>_±_.000|
|**in**|Unseen donor|_._009<sup>ns</sup><br>|_._011<br>|_._010<br>|_._014<br>|_._015<br>|_._013<br>|_._014<br>|_._025<br>|_._**031**<br>|_._012<br>|_._134<br>|_._000<br>|
|**k**||_±_.002|_±_.002|_±_.002|_±_.002|_±_.003|_±_.003|_±_.003|_±_.006|_±_.007|_±_.002|_±_.019|_±_.000|
|**yto**|Unseen cell type|_._011<sup>ns</sup><br>|_._012<br>|_._009<br>|_._007<br>|_._011<br>|_._010<br>|_._009<br>|_._013<br>|_._**017**<br>|_._007<br>|_._106<br>|_._000<br>|
|**C**||_±_.002|_±_.002|_±_.001|_±_.002|_±_.002|_±_.002|_±_.002|_±_.002|_±_.004|_±_.001|_±_.014|_±_.000|
|Dong PBMC|Unseen pert./cell|_._002<sup>ns</sup>|_._002|_._000|_._**206**|_._002|_._002|_._002|_._021|_._189|_._002|_._165|_._000|
|||_±_.001|_±_.001|_±_.000|_±_.079|_±_.001|_±_.001|_±_.001|_±_.009|_±_.063|_±_.001|_±_.064|_±_.000|
||Unseen pert.|_._012<sup>ns</sup><br>_±_.007|_._002<br>_±_.001|_._001<br>_±_.000|_._**185**<br>_±_.036|–|–|–|_._051<br>_±_.017|_._074<br>_±_.017|_._008<br>_±_.003|_._177<br>_±_.040|_._000<br>_±_.000|
||Ud|002<sup>ns</sup>|002|000|**274**|003|003|002|026|158|004|200|000|
||nseen onor|_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.000|_._<br>_±_.037|_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.005|_._<br>_±_.028|_._<br>_±_.001|_._<br>_±_.039|_._<br>_±_.000|
||Unseencelltype|002<sup>ns</sup>|003|002|**272**|009|009|002|043|107|003|174|000|
|||_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.034|_._<br>_±_.002|_._<br>_±_.002|_._<br>_±_.001|_._<br>_±_.006|_._<br>_±_.018|_._<br>_±_.001|_._<br>_±_.026|_._<br>_±_.000|
|**ical**<br>TISCH2|Within study|_._036<sup>ns</sup><br>_±_.004|–|–|–|–|–|–|_·_|_._**048**<br>_±_.005|_._027<br>_±_.004|_._232<br>_±_.013|_._000<br>_±_.000|
|**lin**|Cross study|_._024<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._**050**<br>|_._015<br>|_._303<br>|_._000<br>|
|**C**||_±_.004||||||||_±_.005|_±_.003|_±_.017|_±_.000|



75 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.12** _|_ **PR-AUC across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS **|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._170<sup>ns</sup><br>_±_.011|_._164<br>_±_.012|_·_|_·_|_._245<br>_±_.015|_._265<br>_±_.015|_._200<br>_±_.013|_._231<br>_±_.014|_._**288**<br>_±_.015|_._196<br>_±_.013|_._790<br>_±_.012|_._168<br>_±_.010|
||Unseen pert.|_._219<sup>ns</sup><br>_±_.010|_._196<br>_±_.010|_·_|_·_|–|–|–|_._272<br>_±_.011|_._**347**<br>_±_.011|_._189<br>_±_.009|_._840<br>_±_.007|_._209<br>_±_.008|
||Unseen mechanism|_._232<sup>ns</sup><br>_±_.009|_._205<br>_±_.009|_·_|_·_|–|–|–|_._292<br>_±_.011|_._**373**<br>_±_.013|_._201<br>_±_.008|_._859<br>_±_.007|_._223<br>_±_.008|
||Unseen cell line|_._302<sup>ns</sup><br>|_._238<br>|_·_|_·_|_._328<br>|_._333<br>|_._323<br>|_._308<br>|_._**357**<br>|_._273<br>|_._840<br>|_._222<br>|
|**al**<br>||_±_.013|_±_.010|||_±_.012|_±_.012|_±_.013|_±_.012|_±_.012|_±_.013|_±_.008|_±_.009|
|**mic**<br>EmeraldBay|Unseen pert./cell|_._014<sup>ns</sup><br>_±_.003|_._007<br>_±_.003|_·_|_·_|_._**016**<br>_±_.004|_._016<br>_±_.005|_._010<br>_±_.004|_._013<br>_±_.004|_._012<br>_±_.004|_._015<br>_±_.003|_._371<br>_±_.017|_._013<br>_±_.003|
|**Che**|Unseen pert.|_._058<sup>ns</sup><br>_±_.008|_._046<br>_±_.009|_·_|_·_|–|–|–|_._**068**<br>_±_.013|_._052<br>_±_.009|_._057<br>_±_.009|_._464<br>_±_.020|_._046<br>_±_.007|
||Unseen mechanism|_._015<sup>ns</sup><br>_±_008|_._014<br>_±_011|_·_|_·_|–|–|–|_._**020**<br>_±_012|_._016<br>_±_008|_._018<br>_±_010|_._408<br>_±_033|_._016<br>_±_007|
||Unseen cell line<br>|.<br>_._023<sup>ns</sup><br>_±_.003|.<br>_._013<br>_±_.002|_·_|_·_|_._035<br>_±_.005|_._**035**<br>_±_.005|_._020<br>_±_.004|.<br>_._023<br>_±_.004|.<br>_._020<br>_±_.003|.<br>_._024<br>_±_.003|.<br>_._399<br>_±_.018|.<br>_._022<br>_±_.003|
|SciPlex|Unseen pert./cell|_._025<sup>ns</sup>|_._025|_·_|_·_|_._**037**|_._031|_._023|_._032|_._037|_._029|_._345|_._023|
|||_±_.005|_±_.006|||_±_.008|_±_.007|_±_.005|_±_.007|_±_.007|_±_.007|_±_.026|_±_.005|
||Unseen pert.|_._017<sup>ns</sup><br>_±_.004|_._018<br>_±_.005|_·_|_·_|–|–|–|_._022<br>_±_.006|_._**030**<br>_±_.006|_._014<br>_±_.004|_._333<br>_±_.025|_._016<br>_±_.004|
||Unseen mechanism|_._009<sup>ns</sup><br>_±_.004|_._010<br>_±_.004|_·_|_·_|–|–|–|_._015<br>_±_.008|_._**021**<br>_±_.009|_._008<br>_±_.004|_._415<br>_±_.082|_._010<br>_±_.005|
|L1000|Unseen pert./cell|_._527<sup>ns</sup>|_._434|_·_|_·_|_·_|_·_|_._**541**|_._433|_._446|_._510|_._880|_._435|
|||_±_.017|_±_.016|||||_±_.018|_±_.016|_±_.016|_±_.018|_±_.012|_±_.016|
||Unseen pert.|_._**550**<sup>***</sup>|_._506|_·_|_·_|–|–|–|_._481|_._475|_._547|_._873|_._461|
|||_±_.014|_±_.013||||||_±_.013|_±_.014|_±_.014|_±_.011|_±_.014|
||Unseen cell line|_._**501**<sup>ns</sup><br>_±_.044|_._460<br>_±_.040|_·_|_·_|_·_|_·_|_._500<br>_±_.044|_._471<br>_±_.039|_._345<br>_±_.034|_._483<br>_±_.040|_._830<br>_±_.024|_._342<br>_±_.033|
|Nadig/Repl.|HepG2|_._090<sup>ns</sup><br>_±_.005|_._094<br>_±_.005|_._063<br>_±_.003|_._**227**<br>_±_.010|–|–|–|_._151<br>_±_.008|_._149<br>_±_.007|_._086<br>_±_.004|_._724<br>_±_.012|_._089<br>_±_.005|
||Jurkat|_._050<sup>ns</sup><br>|_._071<br>|_._037<br>|_._**192**<br>|–|–|–|_._101<br>|_._138<br>|_._045<br>|_._661<br>|_._053<br>|
|**tic**|K562|_±_.003<br>_._089<sup>ns</sup><br>_±_004|_±_.004<br>_._107<br>_±_005|_±_.002<br>_._065<br>_±_003|_±_.010<br>_._**189**<br>_±_009|–|–|–|_±_.006<br>_._147<br>_±_008|_±_.006<br>_._156<br>_±_007|_±_.003<br>_._078<br>_±_004|_±_.011<br>_._705<br>_±_013|_±_.003<br>_._088<br>_±_004|
|**ene**|RPE1|.<br>_._085<sup>ns</sup>|.<br>_._080|.<br>_._057|.<br>_._**226**|–|–|–|.<br>_._148|.<br>_._138|.<br>_._081|.<br>_._712|.<br>_._081|
|**G**||_±_.004|_±_.004|_±_.003|_±_.010||||_±_.008|_±_.006|_±_.004|_±_.011|_±_.004|
|VCC|Unseen gene KD|_._145<sup>ns</sup>|_._171|_._116|_._**201**|–|–|–|_._158|_._190|_._129|_._679|_._154|
|||_±_.013|_±_.016|_±_.011|_±_.019||||_±_.016|_±_.017|_±_.012|_±_.024|_±_.015|
|Norman|Both genes seen|_._170<sup>ns</sup>|_._073|_._065|_._200|–|–|–|_._164|_._**221**|_._140|_._834|_._099|
|||_±_.013|_±_.008|_±_.006|_±_.022||||_±_.016|_±_.015|_±_.016|_±_.015|_±_.009|
||One gene seen|_._083|_._057|_._056|_._**185**|–|–|–|_._139|_._164|_._094|_._718|_._081|
|||_±_.004|_±_.003|_±_.003|_±_.011||||_±_.008|_±_.009|_±_.006|_±_.017|_±_.004|
||Both genes unseen|_._063<br>_±_.008|_._039<br>_±_.006|_._038<br>_±_.005|_._**212**<br>_±_.033|–|–|–|_._127<br>_±_.020|_._141<br>_±_.018|_._059<br>_±_.008|_._797<br>_±_.043|_._063<br>_±_.009|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._033<sup>ns</sup><br>_±_.006|_._035<br>_±_.007|_._039<br>_±_.007|_._032<br>_±_.006|_._049<br>_±_.007|_._057<br>_±_.010|_._038<br>_±_.007|_._050<br>_±_.009|_._**059**<br>_±_.009|_._034<br>_±_.006|_._487<br>_±_.023|_._032<br>_±_.006|
|**e**|Unseen pert.|_._025<sup>ns</sup><br>_±_005|_._025<br>_±_005|_._029<br>_±_006|_._023<br>_±_005|–|–|–|_._036<br>_±_007|_._**037**<br>_±_007|_._022<br>_±_005|_._467<br>_±_019|_._023<br>_±_005|
|**in**|Unseen donor|.<br>_._024<sup>ns</sup>|.<br>_._028|.<br>_._033|.<br>_._025|_._047|_._**051**|_._028|.<br>_._040|.<br>_._046|.<br>_._027|.<br>_._486|.<br>_._025|
|**k**||_±_.005|_±_.005|_±_.006|_±_.005|_±_.007|_±_.008|_±_.006|_±_.008|_±_.008|_±_.006|_±_.021|_±_.005|
|**yto**|Unseen cell type|_._020<sup>ns</sup><br>|_._015<br>|_._020<br>|_._014<br>|_._**033**<br>|_._028<br>|_._018<br>|_._023<br>|_._029<br>|_._018<br>|_._436<br>|_._015<br>|
|**C**||_±_.004|_±_.002|_±_.003|_±_.002|_±_.004|_±_.004|_±_.004|_±_.004|_±_.005|_±_.003|_±_.018|_±_.002|
|Dong PBMC|Unseen pert./cell|_._010|_._009|_._010|_._068|_._220|_._327|_._012|_._143|_._**376**|_._011|_._731|_._011|
|||_±_.003|_±_.002|_±_.002|_±_.018|_±_.074|_±_.091|_±_.003|_±_.039|_±_.077|_±_.003|_±_.116|_±_.003|
||Unseen pert.|_._033<sup>ns</sup><br>_±_.013|_._020<br>_±_.008|_._022<br>_±_.008|_._114<br>_±_.033|–|–|–|_._094<br>_±_.025|_._**160**<br>_±_.027|_._027<br>_±_.010|_._800<br>_±_.026|_._029<br>_±_.011|
||Ud|009<sup>ns</sup>|008|007|052|**222**|176|011|121|192|011|708|009|
||nseen onor|_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.001|_._<br>_±_.008|_._<br>_±_.035|_._<br>_±_.031|_._<br>_±_.001|_._<br>_±_.021|_._<br>_±_.029|_._<br>_±_.001|_._<br>_±_.047|_._<br>_±_.001|
||Unseencelltype|029<sup>ns</sup>|018|016|128|157|115|026|084|**203**|025|716|018|
|||_._<br>_±_.005|_._<br>_±_.003|_._<br>_±_.002|_._<br>_±_.024|_._<br>_±_.021|_._<br>_±_.019|_._<br>_±_.004|_._<br>_±_.013|_._<br>_±_.028|_._<br>_±_.004|_._<br>_±_.040|_._<br>_±_.003|
|**ical**<br>TISCH2|Within study|_._046<sup>ns</sup><br>_±_.004|–|–|–|–|–|–|_·_|_._**134**<br>_±_.008|_._052<br>_±_.004|_._681<br>_±_.010|_._059<br>_±_.005|
|**lin**|Cross study|_._047<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._**099**<br>|_._053<br>|_._673<br>|_._061<br>|
|**C**||_±_.005||||||||_±_.008|_±_.005|_±_.014|_±_.006|



76 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.13** _|_ **ROC-AUC across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. 

|**Dataset**|**Split**|**CG**<br>|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._493<sup>ns</sup><br>_±_.006|_._446<br>_±_.006|_·_|_·_|_._646<br>_±_.005|_._654<br>_±_.006|_._565<br>_±_.008|_._635<br>_±_.005|_._**659**<br>_±_.005|_._573<br>_±_.005|_._946<br>_±_.001|_._501<br>_±_.001|
||Unseen pert.|_._510<sup>ns</sup>|_._426|_·_|_·_|–|–|–|_._624|_._**668**|_._457|_._945|_._503|
|||_±_.006|_±_.006||||||_±_.004|_±_.004|_±_.004|_±_.001|_±_.001|
||Unseen mechanism|_._520<sup>ns</sup><br>_±_.005|_._432<br>_±_.005|_·_|_·_|–|–|–|_._633<br>_±_.003|_._**674**<br>_±_.005|_._461<br>_±_.003|_._949<br>_±_.001|_._505<br>_±_.002|
||Unseen cell line|_._640<sup>ns</sup><br>|_._507<br>|_·_|_·_|_._673<br>|_._**676**<br>|_._656<br>|_._663<br>|_._667<br>|_._597<br>|_._944<br>|_._506<br>|
|**al**<br>||_±_.004|_±_.002|||_±_.003|_±_.002|_±_.006|_±_.002|_±_.004|_±_.005|_±_.001|_±_.001|
|**ic**<br>EmeraldBay|Unseen pert./cell|_._548<sup>ns</sup><br>|_._385<br>|_·_|_·_|_._**657**<br>|_._648<br>|_._564<br>|_._634<br>|_._606<br>|_._570<br>|_._965<br>|_._500<br>|
|**m**||_±_.013|_±_.015|||_±_.014|_±_.014|_±_.016|_±_.013|_±_.014|_±_.012|_±_.004|_±_.001|
|**Che**|Unseen pert.|_._588<sup>ns</sup><br>_±_.008|_._451<br>_±_.015|_·_|_·_|–|–|–|_._**649**<br>_±_.011|_._620<br>_±_.011|_._526<br>_±_.007|_._958<br>_±_.002|_._504<br>_±_.002|
||Unseen mechanism|_._475<sup>ns</sup><br>_±_011|_._326<br>_±_025|_·_|_·_|–|–|–|_._**684**<br>_±_022|_._675<br>_±_025|_._427<br>_±_014|_._979<br>_±_003|_._504<br>_±_005|
||Unseen cell line<br>|.<br>_._590<sup>ns</sup><br>_±_.009|.<br>_._441<br>_±_.017|_·_|_·_|_._**685**<br>_±_.018|_._682<br>_±_.018|_._583<br>_±_.015|.<br>_._652<br>_±_.014|.<br>_._640<br>_±_.015|.<br>_._566<br>_±_.007|.<br>_._962<br>_±_.003|.<br>_._511<br>_±_.003|
|SciPlex|Unseen pert./cell|_._554<sup>ns</sup>|_._511|_·_|_·_|_._533|_._513|_._504|_._509|_._**573**|_._533|_._962|_._501|
|||_±_.012|_±_.014|||_±_.017|_±_.017|_±_.004|_±_.016|_±_.012|_±_.016|_±_.003|_±_.003|
||Unseen pert.|_._580<sup>ns</sup><br>_±_.015|_._546<br>_±_.012|_·_|_·_|–|–|–|_._533<br>_±_.012|_._**598**<br>_±_.013|_._492<br>_±_.013|_._965<br>_±_.003|_._501<br>_±_.002|
||Unseen mechanism|_._**582**<sup>ns</sup><br>_±_.030|_._498<br>_±_.027|_·_|_·_|–|–|–|_._478<br>_±_.042|_._576<br>_±_.029|_._513<br>_±_.033|_._968<br>_±_.008|_._496<br>_±_.003|
|L1000|Unseen pert./cell|_._599<sup>ns</sup>|_._482|_·_|_·_|_·_|_·_|_._**621**|_._477|_._507|_._595|_._933|_._501|
|||_±_.010|_±_.010|||||_±_.010|_±_.009|_±_.007|_±_.010|_±_.009|_±_.006|
||Unseen pert.|_._**592**<sup>***</sup><br>_±_.009|_._538<br>_±_.008|_·_|_·_|–|–|–|_._488<br>_±_.008|_._498<br>_±_.006|_._579<br>_±_.008|_._937<br>_±_.007|_._494<br>_±_.004|
||Unseen cell line|_._**595**<sup>ns</sup><br>_±_.034|_._561<br>_±_.032|_·_|_·_|_·_|_·_|_._593<br>_±_.034|_._580<br>_±_.032|_._454<br>_±_.022|_._621<br>_±_.029|_._938<br>_±_.006|_._461<br>_±_.019|
|Nadig/Repl.|HepG2|_._541<sup>ns</sup><br>_±_.004|_._537<br>_±_.003|_._347<br>_±_.006|_._**738**<br>_±_.006|–|–|–|_._664<br>_±_.004|_._578<br>_±_.002|_._528<br>_±_.004|_._942<br>_±_.003|_._502<br>_±_.000|
||Jkt|488<sup>ns</sup>|551|313|**747**|–|–|–|665|625|450|942|500|
||ura|_._<br>_±_.006|_._<br>_±_.005|_._<br>_±_.008|_._<br>_±_.010||||_._<br>_±_.006|_._<br>_±_.005|_._<br>_±_.006|_._<br>_±_.002|_._<br>_±_.000|
|**tic**|K562|_._507<sup>ns</sup><br>_±_006|_._543<br>_±_005|_._349<br>_±_007|_._**693**<br>_±_007|–|–|–|_._658<br>_±_005|_._594<br>_±_003|_._467<br>_±_006|_._932<br>_±_003|_._501<br>_±_000|
|**ene**|RPE1|.<br>_._554<sup>ns</sup>|.<br>_._502|.<br>_._340|.<br>_._**745**|–|–|–|.<br>_._675|.<br>_._587|.<br>_._540|.<br>_._942|.<br>_._501|
|**G**||_±_.004|_±_.004|_±_.005|_±_.005||||_±_.004|_±_.002|_±_.004|_±_.002|_±_.000|
|VCC|Unseen gene KD|_._490<sup>ns</sup>|_._517|_._388|_._**570**|–|–|–|_._489|_._541|_._456|_._929|_._500|
|||_±_.006|_±_.004|_±_.009|_±_.010||||_±_.005|_±_.003|_±_.006|_±_.003|_±_.000|
|Norman|Both genes seen|_._695|_._337|_._290|_._**729**|–|–|–|_._699|_._636|_._660|_._969|_._500|
|||_±_.008|_±_.017|_±_.008|_±_.011||||_±_.005|_±_.005|_±_.011|_±_.002|_±_.000|
||One gene seen|_._546|_._333|_._327|_._**700**|–|–|–|_._653|_._609|_._585|_._940|_._500|
|||_±_.005|_±_.008|_±_.007|_±_.009||||_±_.007|_±_.003|_±_.007|_±_.004|_±_.000|
||Both genes unseen|_._544|_._316|_._294|_._**786**|–|–|–|_._690|_._611|_._517|_._973|_._500|
|||_±_.014|_±_.022|_±_.025|_±_.027||||_±_.017|_±_.008|_±_.010|_±_.006|_±_.000|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._546<sup>ns</sup><br>_±_.009|_._460<br>_±_.011|_._556<br>_±_.007|_._498<br>_±_.002|_._634<br>_±_.010|_._629<br>_±_.007|_._545<br>_±_.007|_._627<br>_±_.008|_._**656**<br>_±_.009|_._542<br>_±_.007|_._970<br>_±_.002|_._502<br>_±_.001|
|**e**|Unseen pert.|_._534<sup>ns</sup><br>_±_008|_._463<br>_±_011|_._559<br>_±_008|_._501<br>_±_002|–|–|–|_._641<br>_±_008|_._**650**<br>_±_007|_._439<br>_±_007|_._970<br>_±_002|_._501<br>_±_002|
|**in**|Unseen donor|.<br>_._442<sup>ns</sup>|.<br>_._486|.<br>_._566|.<br>_._502|_._650|_._652|_._542|.<br>_._651|.<br>_._**669**|.<br>_._523|.<br>_._974|.<br>_._501|
|**k**||_±_.011|_±_.012|_±_.010|_±_.002|_±_.012|_±_.011|_±_.010|_±_.007|_±_.008|_±_.008|_±_.002|_±_.002|
|**yto**|Unseen cell type|_._592<sup>ns</sup>|_._487|_._600|_._497|_._**663**|_._616|_._562|_._650|_._651|_._545|_._974|_._504|
|**C**||_±_.008|_±_.009|_±_.008|_±_.001|_±_.009|_±_.009|_±_.008|_±_.008|_±_.008|_±_.008|_±_.002|_±_.002|
|Dong PBMC|Unseen pert./cell|_._491|_._369|_._433|_._847|_._802|_._797|_._556|_._**913**|_._896|_._525|_._994|_._500|
|||_±_.041|_±_.050|_±_.078|_±_.009|_±_.079|_±_.113|_±_.006|_±_.020|_±_.026|_±_.004|_±_.002|_±_.000|
||Unseen pert.|_._603<sup>ns</sup><br>_±_.017|_._330<br>_±_.024|_._422<br>_±_.032|_._**854**<br>_±_.010|–|–|–|_._821<br>_±_.017|_._753<br>_±_.018|_._530<br>_±_.029|_._990<br>_±_.003|_._503<br>_±_.002|
||Ud|519<sup>ns</sup>|461|395|832|849|835|587|**858**|772|571|993|505|
||nseen onor|_._<br>_±_.018|_._<br>_±_.021|_._<br>_±_.025|_._<br>_±_.020|_._<br>_±_.026|_._<br>_±_.026|_._<br>_±_.017|_._<br>_±_.022|_._<br>_±_.027|_._<br>_±_.024|_._<br>_±_.001|_._<br>_±_.006|
||Unseencelltype|641<sup>ns</sup>|432|420|**819**|813|768|600|758|799|592|986|497|
|||_._<br>_±_.017|_._<br>_±_.029|_._<br>_±_.025|_._<br>_±_.017|_._<br>_±_.012|_._<br>_±_.023|_._<br>_±_.018|_._<br>_±_.019|_._<br>_±_.020|_._<br>_±_.020|_._<br>_±_.002|_._<br>_±_.003|
|**al**<br>TISCH2|Withinstudy|391<sup>ns</sup>|–|–|–|–|–|–|_·_|**682**|489|977|510|
|**ic**<br>||_._<br>_±_.006||||||||_._<br>_±_.007|_._<br>_±_.006|_._<br>_±_.001|_._<br>_±_.003|
|**lin**|Cross study|_._402<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._**604**<br>|_._492<br>|_._970<br>|_._506<br>|
|**C**||_±_.006||||||||_±_.007|_±_.004|_±_.002|_±_.002|



77 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.14** _|_ **DE direction match across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP**|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**884**<sup>***</sup><br>_±_.005|_._834<br>_±_.006|_·_|_·_|_._704<br>_±_.010|_._689<br>_±_.012|_._840<br>_±_.010|_._694<br>_±_.012|_._629<br>_±_.009|_._783<br>_±_.008|_._987<br>_±_.001|_._480<br>_±_.006|
||Unseen pert.|_._**806**<sup>***</sup><br>_±_.010|_._698<br>_±_.010|_·_|_·_|–|–|–|_._625<br>_±_.013|_._647<br>_±_.010|_._619<br>_±_.008|_._989<br>_±_.001|_._487<br>_±_.006|
||Unseen mechanism|_._**822**<sup>***</sup><br>_±_.006|_._736<br>_±_.009|_·_|_·_|–|–|–|_._648<br>_±_.009|_._655<br>_±_.008|_._658<br>_±_.007|_._990<br>_±_.001|_._492<br>_±_.006|
|**l**|Unseen cell line|_._**873**<sup>***</sup><br>|_._641<br>|_·_|_·_|_._568<br>|_._573<br>|_._858<br>|_._581<br>|_._651<br>|_._777<br>|_._987<br>|_._501<br>|
|**ca**||_±_.005|_±_.007|||_±_.007|_±_.007|_±_.006|_±_.005|_±_.007|_±_.009|_±_.001|_±_.005|
|**mi**<br>EmeraldBay|Unseen pert./cell|_._**905**<sup>***</sup>|_._716|_·_|_·_|_._721|_._693|_._819|_._499|_._580|_._751|_._992|_._440|
|**e**||_±_.011|_±_.026|||_±_.022|_±_.028|_±_.018|_±_.030|_±_.024|_±_.018|_±_.003|_±_.017|
|**Ch**|Unseen pert.|_._**766**<sup>***</sup><br>|_._696<br>|_·_|_·_|–|–|–|_._418<br>|_._593<br>|_._569<br>|_._984<br>|_._446<br>|
|||_±_.012|_±_.018||||||_±_.018|_±_.018|_±_.011|_±_.002|_±_.010|
||Unseen mechanism|_._**818**<sup>***</sup><br>|_._711<br>|_·_|_·_|–|–|–|_._643<br>|_._527<br>|_._621<br>|_._992<br>|_._479<br>|
|||_±_.021|_±_.034||||||_±_.045|_±_.038|_±_.03|_±_.004|_±_.039|
||Unseen cell line|_._**855**<sup>***</sup><br>_±_.012|_._702<br>_±_.027|_·_|_·_|_._619<br>_±_.029|_._649<br>_±_.028|_._678<br>_±_.031|_._526<br>_±_.031|_._613<br>_±_.025|_._701<br>_±_.010|_._993<br>_±_.002|_._407<br>_±_.012|
|SciPlex|Unseen pert./cell|_._**822**<sup>***</sup><br>|_._663<br>|_·_|_·_|_._281<br>|_._340<br>|_._414<br>|_._306<br>|_._416<br>|_._577<br>|_._981<br>|_._424<br>|
|||_±_.018|_±_.021|||_±_.021|_±_.025|_±_.026|_±_.024|_±_.025|_±_.025|_±_.003|_±_.024|
||Unseen pert.|_._**790**<sup>***</sup><br>_±_.022|_._663<br>_±_.021|_·_|_·_|–|–|–|_._363<br>_±_.024|_._393<br>_±_.020|_._624<br>_±_.020|_._982<br>_±_.004|_._411<br>_±_.023|
||Unseen mechanism|_._**817**<sup>*</sup><br>_±_.042|_._677<br>_±_.039|_·_|_·_|–|–|–|_._308<br>_±_.058|_._433<br>_±_.054|_._605<br>_±_.061|_._977<br>_±_.013|_._326<br>_±_.057|
|L1000|Unseen pert./cell|_._763<sup>ns</sup><br>_±_.015|_._401<br>_±_.020|_·_|_·_|_·_|_·_|_._**774**<br>_±_.016|_._569<br>_±_.014|_._529<br>_±_.016|_._718<br>_±_.017|_._984<br>_±_.008|_._444<br>_±_.018|
||Unseen pert.|_._**630**<sup>*</sup><br>|_._479<br>|_·_|_·_|–|–|–|_._593<br>|_._478<br>|_._581<br>|_._986<br>|_._463<br>|
||Unseen cell line|_±_.017<br>_._612<sup>ns</sup><br>_±_.056|_±_.018<br>_._607<br>_±_.033|_·_|_·_|_·_|_·_|_._**617**<br>_±_.055|_±_.012<br>_._589<br>_±_.044|_±_.013<br>_._426<br>_±_.048|_±_.01<br>_._619<br>_±_.053|_±_.006<br><br><br>_._998<br>_±_.001|_±_.014<br>_._426<br>_±_.035|
|Nadig/Repl.|HepG2|_._**816**<sup>***</sup><br>_±_.006<br>|_._681<br>_±_.006|_._711<br>_±_.005|_._413<br>_±_.010|–|–|–|_._610<br>_±_.009|_._494<br>_±_.009|_._804<br>_±_.007|_._966<br>_±_.002|_._442<br>_±_.009|
||Jurkat|_._**773**<sup>***</sup>|_._590|_._644|_._418|–|–|–|_._594|_._475|_._717|_._962|_._434|
|||_±_.008|_±_.013|_±_.006|_±_.020||||_±_.018|_±_.011|_±_.009|_±_.002|_±_.008|
|**tic**|K562|_._**758**<sup>***</sup>|_._649|_._662|_._357|–|–|–|_._487|_._467|_._721|_._956|_._445|
|**ne**||_±_.007|_±_.013|_±_.007|_±_.018||||_±_.015|_±_.006|_±_.008|_±_.003|_±_.006|
|**Ge**|RPE1|_._**818**<sup>***</sup>|_._728|_._713|_._456|–|–|–|_._612|_._487|_._805|_._962|_._429|
|||_±_.007|_±_.006|_±_.005|_±_.011||||_±_.011|_±_.007|_±_.008|_±_.002|_±_.008|
|VCC|Unseen gene KD|_._**624**<sup>***</sup><br>_±_.007|_._516<br>_±_.005|_._541<br>_±_.005|_._436<br>_±_.009|–|–|–|_._453<br>_±_.008|_._464<br>_±_.005|_._586<br>_±_.007|_._975<br>_±_.003|_._461<br>_±_.005|
|Norman|Both genes seen|_._**868**<sup>***</sup><br>_±_.013|_._768<br>_±_.027|_._746<br>_±_.016|_._600<br>_±_.023|–|–|–|_._673<br>_±_.018|_._572<br>_±_.012|_._747<br>_±_.023|_._995<br>_±_.001|_._486<br>_±_.017|
||One gene seen|_._**764**<sup>*</sup><br>|_._739<br>|_._732<br>|_._512<br>|–|–|–|_._559<br>|_._498<br>|_._727<br>|_._961<br>|_._448<br>|
|||_±_.007|_±_.011|_±_.009|_±_.013||||_±_.015|_±_.008|_±_.011|_±_.005|_±_.007|
||Bothgenesunseen|**854**<sup>ns</sup>|826|825|574|–|–|–|658|606|807|990|481|
|||_._<br>_±_.012|_._<br>_±_.024|_._<br>_±_.010|_._<br>_±_.040||||_._<br>_±_.036|_._<br>_±_.026|_._<br>_±_.012|_._<br>_±_.008|_._<br>_±_.030|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._**846**<sup>ns</sup><br>_±_.011|_._730<br>_±_.016|_._703<br>_±_.016|_._033<br>_±_.003|_._543<br>_±_.016|_._607<br>_±_.017|_._836<br>_±_.010|_._575<br>_±_.017|_._565<br>_±_.015|_._777<br>_±_.012|_._989<br>_±_.002|_._471<br>_±_.013|
||Unseen pert.|**714**<sup>ns</sup>|706|696|040|–|–|–|585|563|594|990|437|
|||_._<br>013|_._<br>013|_._<br>015|_._<br>003||||_._<br>015|_._<br>014|_._<br>01|_._<br>002|_._<br>012|
|**ine**|Unseen donor|_±_.<br>_._**791**<sup>ns</sup>|_±_.<br>_._690|_±_.<br>_._643|_±_.<br>_._033|_._582|_._604|_._783|_±_.<br>_._546|_±_.<br>_._558|_±_.<br>_._753|_±_.<br><br>_._992|_±_.<br>_._463|
|**k**||_±_.016|_±_.019|_±_.017|_±_.003|_±_.017|_±_.020|_±_.017|_±_.016|_±_.015|_±_.016|_±_.001|_±_.016|
|**yto**|Unseen cell type|_._**833**<sup>***</sup>|_._782|_._719|_._032|_._616|_._642|_._797|_._623|_._554|_._782|_._991|_._461|
|**C**||_±_.010|_±_.014|_±_.016|_±_.003|_±_.016|_±_.016|_±_.011|_±_.016|_±_.012|_±_.013|_±_.002|_±_.013|
|Dong PBMC|Unseen pert./cell|_._973|_._779|_._861|_._299|_._720|_._867|_._**991**|_._884|_._928|_._864|1_._000|_._371|
|||_±_.012|_±_.195|_±_.036|_±_.077|_±_.182|_±_.092|_±_.004|_±_.030|_±_.018|_±_.092|_±_.000|_±_.094|
||Unseen pert.|_._**946**<sup>ns</sup><br>_±_.018|_._865<br>_±_.037|_._691<br>_±_.036|_._404<br>_±_.040|–|–|–|_._814<br>_±_.034|_._753<br>_±_.037|_._831<br>_±_.045|1_._000<br>_±_.000|_._503<br>_±_.035|
||Unseen donor|_._**939**<sup>*</sup>|_._908|_._671|_._426|_._831|_._840|_._914|_._797|_._803|_._862|1_._000|_._430|
|||_±_.030|_±_.019|_±_.050|_±_.050|_±_.051|_±_.048|_±_.035|_±_.046|_±_.047|_±_.042|_±_.000|_±_.038|
||Unseen cell type|_._**904**<sup>*</sup><br>|_._847<br>|_._694<br>|_._319<br>|_._750<br>|_._688<br>|_._818<br>|_._654<br>|_._746<br>|_._885<br>|_._999<br>|_._485<br>|
|||_±_.019|_±_.036|_±_.046|_±_.045|_±_.036|_±_.049|_±_.042|_±_.038|_±_.045|_±_.018|_±_.000|_±_.030|
|**l**<br>TISCH2|Withinstud|<sup>***</sup>|||||||||||42|
|**ica**<br>|y|_._**908**<br>_±_.007|–|–|–|–|–|–|_·_|_._605<br>_±_.014|_._69<br>_±_.011|_._993<br>_±_.001|_._8<br>_±_.009|
|**lin**|Cross study|_._**694**<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._543<br>|_._526<br>|_._990<br>|_._488<br>|
|**C**||_±_.018||||||||_±_.014|_±_.010|_±_.003|_±_.011|



78 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.15** _|_ **DE significant-gene recall across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. 

|**Dataset**|**Split**|**CG**<br>|**TxPert **|**GEARS **|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._699<sup>ns</sup><br>_±_.010|_._**733**<br>_±_.010|_·_|_·_|_._581<br>_±_.014|_._572<br>_±_.015|_._674<br>_±_.016|_._666<br>_±_.014|_._251<br>_±_.010|_._530<br>_±_.012|_._831<br>_±_.004|_._000<br>_±_.000|
||Unseen pert.|_._636<sup>ns</sup>|_._**751**|_·_|_·_|–|–|–|_._722|_._286|_._396|_._838|_._000|
|||_±_.011|_±_.009||||||_±_.009|_±_.010|_±_.008|_±_.003|_±_.000|
||Unseen mechanism|_._660<sup>ns</sup><br>_±_.010|_._**748**<br>_±_.007|_·_|_·_|–|–|–|_._722<br>_±_.006|_._268<br>_±_.009|_._405<br>_±_.007|_._848<br>_±_.004|_._000<br>_±_.000|
||Unseen cell line|_._710<sup>ns</sup><br>|_._**893**<br>|_·_|_·_|_._784<br>|_._777<br>|_._737<br>|_._850<br>|_._342<br>|_._594<br>|_._840<br>|_._000<br>|
|**al**<br>||_±_.007|_±_.002|||_±_.005|_±_.005|_±_.008|_±_.004|_±_.008|_±_.009|_±_.003|_±_.000|
|**ic**<br>EmeraldBay|Unseen pert./cell|_._764<sup>ns</sup><br>|_._**764**<br>|_·_|_·_|_._463<br>|_._447<br>|_._519<br>|_._705<br>|_._227<br>|_._543<br>|_._831<br>|_._000<br>|
|**m**||_±_.023|_±_.023|||_±_.029|_±_.032|_±_.037|_±_.023|_±_.017|_±_.027|_±_.015|_±_.000|
|**Che**|Unseen pert.|_._624<sup>ns</sup><br>_±_.016|_._**836**<br>_±_.016|_·_|_·_|–|–|–|_._726<br>_±_.018|_._247<br>_±_.018|_._517<br>_±_.013|_._824<br>_±_.009|_._000<br>_±_.000|
||Unseen mechanism|_._403<sup>ns</sup><br>_±_037|_._722<br>_±_032|_·_|_·_|–|–|–|_._**774**<br>_±_032|_._342<br>_±_046|_._332<br>_±_035|_._880<br>_±_014|_._000<br>_±_000|
||Unseen cell line|.<br>_._577<sup>ns</sup>|.<br>_._**818**|_·_|_·_|_._595|_._618|_._535|.<br>_._718|.<br>_._258|.<br>_._512|.<br>_._828|.<br>_._000|
|||_±_.017|_±_.020|||_±_.028|_±_.028|_±_.033|_±_.027|_±_.023|_±_.017|_±_.011|_±_.000|
|SciPlex|Unseen pert./cell|_._776<sup>ns</sup>|_._**892**|_·_|_·_|_._463|_._264|_._011|_._348|_._186|_._382|_._793|_._004|
|||_±_.019|_±_.016|||_±_.027|_±_.020|_±_.011|_±_.024|_±_.019|_±_.026|_±_.021|_±_.004|
||Unseen pert.|_._672<sup>ns</sup><br>_±_.025|_._**916**<br>_±_.014|_·_|_·_|–|–|–|_._383<br>_±_.022|_._221<br>_±_.018|_._449<br>_±_.026|_._832<br>_±_.013|_._000<br>_±_.000|
||Unseen mechanism|_._660<sup>ns</sup><br>_±_.064|_._**891**<br>_±_.033|_·_|_·_|–|–|–|_._388<br>_±_.070|_._201<br>_±_.033|_._497<br>_±_.076|_._859<br>_±_.028|_._000<br>_±_.000|
|L1000|Unseen pert./cell|_._271<sup>ns</sup>|_._**838**|_·_|_·_|_·_|_·_|_._465|_._486|_._036|_._393|_._874|_._000|
|||_±_.020|_±_.018|||||_±_.023|_±_.020|_±_.007|_±_.023|_±_.013|_±_.000|
||Unseen pert.|_._373<sup>ns</sup>|_._**960**|_·_|_·_|–|–|–|_._579|_._042|_._279|_._872|_._000|
|||_±_.018<br><sup>ns</sup>|_±_.004<br>||||||_±_.014<br>|_±_.006<br>|_±_.016<br>|_±_.010<br>|_±_.000<br>|
||Unseen cell line|_._492<br>_±_.050|_._**928**<br>_±_.011|_·_|_·_|_·_|_·_|_._505<br>_±_.053|_._738<br>_±_.024|_._006<br>_±_.002|_._520<br>_±_.048|_._539<br>_±_.084|_._000<br>_±_.000|
|Nadig/Repl.|HepG2|_._547<sup>ns</sup><br>_±_.008|_._658<br>_±_.008|_._454<br>_±_.008|_._**810**<br>_±_.009|–|–|–|_._474<br>_±_.013|_._088<br>_±_.005|_._512<br>_±_.010|_._792<br>_±_.008|_._001<br>_±_.000|
||Jkt|565<sup>ns</sup>|711|468|**835**|–|–|–|542|186|466|794|001|
||ura|_._<br>_±_.011|_._<br>_±_.009|_._<br>_±_.013|_._<br>_±_.011||||_._<br>_±_.012|_._<br>_±_.008|_._<br>_±_.013|_._<br>_±_.007|_._<br>_±_.000|
|**ic**|K562|_._636<sup>ns</sup>|_._747|_._569|_._**803**|–|–|–|_._555|_._139|_._555|_._778|_._001|
|**et**||_±_009|_±_007|_±_009|_±_012||||_±_013|_±_004|_±_010|_±_009|_±_000|
|**en**|RPE1|.<br>_._594<sup>ns</sup>|.<br>_._677|.<br>_._465|.<br>_._**805**|–|–|–|.<br>_._526|.<br>_._126|.<br>_._562|.<br>_._810|.<br>_._001|
|**G**||_±_.009|_±_.008|_±_.009|_±_.008||||_±_.012|_±_.004|_±_.010|_±_.006|_±_.000|
|VCC|Unseen gene KD|_._516<sup>ns</sup>|_._741|_._325|_._**895**|–|–|–|_._464|_._105|_._357|_._799|_._000|
|||_±_.013|_±_.012|_±_.014|_±_.011||||_±_.013|_±_.004|_±_.013|_±_.009|_±_.000|
|Norman|Both genes seen|_._720|_._664|_._576|_._**951**|–|–|–|_._784|_._188|_._523|_._852|_._000|
|||_±_.026|_±_.037|_±_.017|_±_.006||||_±_.014|_±_.009|_±_.030|_±_.006|_±_.000|
||One gene seen|_._560<br>_±_.009|_._562<br>_±_.014|_._575<br>_±_.010|_._**843**<br>_±_.013|–|–|–|_._657<br>_±_.013|_._153<br>_±_.005|_._492<br>_±_.012|_._793<br>_±_.009|_._000<br>_±_.000|
||Both genes unseen|_._511<br>_±_.022|_._514<br>_±_.044|_._464<br>_±_.021|_._**903**<br>_±_.041|–|–|–|_._653<br>_±_.050|_._118<br>_±_.011|_._392<br>_±_.021|_._845<br>_±_.025|_._000<br>_±_.000|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._836<sup>ns</sup><br>_±_.011|_._864<br>_±_.010|_._**878**<br>_±_.008|_._047<br>_±_.004|_._645<br>_±_.016|_._674<br>_±_.013|_._661<br>_±_.018|_._733<br>_±_.012|_._367<br>_±_.016|_._642<br>_±_.015|_._852<br>_±_.008|_._000<br>_±_.000|
|**e**|Unseen pert.|_._635<sup>ns</sup><br>_±_.017|_._873<br>_±_.011|_._**883**<br>_±_.007|_._044<br>_±_.004|–|–|–|_._750<br>_±_.015|_._342<br>_±_.013|_._486<br>_±_.014|_._848<br>_±_.008|_._000<br>_±_.000|
|**in**|Unseen donor|_._684<sup>ns</sup><br>|_._**878**|_._877|_._051|_._699|_._709<br>|_._586|_._768|_._369<br>|_._597|_._873|_._000|
|**k**||_±_.017|_±_.009|_±_.008|_±_.005|_±_.016|_±_.014|_±_.020|_±_.012|_±_.014|_±_.019|_±_.008|_±_.000|
|**yto**|Unseen cell type|_._698<sup>ns</sup><br>|_._894<br>|_._**895**<br>|_._039<br>|_._650<br>|_._590<br>|_._631<br>|_._760<br>|_._367<br>|_._624<br>|_._860<br>|_._000<br>|
|**C**||_±_.017|_±_.007|_±_.006|_±_.004|_±_.013|_±_.014|_±_.019|_±_.012|_±_.012|_±_.018|_±_.008|_±_.000|
|Dong PBMC|Unseen pert./cell|_._946|_._829|_._650|_._**967**|_._601|_._623|_._601|_._951|_._709|_._774|_._913|_._000|
|||_±_.016|_±_.084|_±_.047|_±_.013|_±_.153|_±_.158|_±_.042|_±_.020|_±_.074|_±_.071|_±_.024|_±_.000|
||Unseen pert.|_._874<sup>ns</sup><br>_±_.028|_._792<br>_±_.022|_._571<br>_±_.038|_._**957**<br>_±_.010|–|–|–|_._870<br>_±_.013|_._365<br>_±_.035|_._695<br>_±_.071|_._902<br>_±_.010|_._000<br>_±_.000|
||Unseendonor|838<sup>ns</sup>|863|435|**879**|755|718|701|838|464|698|913|000|
|||_._<br>_±_.028|_._<br>_±_.020|_._<br>_±_.042|_._<br>_±_.044|_._<br>_±_.051|_._<br>_±_.047|_._<br>_±_.065|_._<br>_±_.048|_._<br>_±_.053|_._<br>_±_.064|_._<br>_±_.010|_._<br>_±_.000|
||Unseencelltype|800<sup>ns</sup>|841|669|**963**|764|728|716|836|515|697|914|000|
|||_._<br>_±_.030|_._<br>_±_.048|_._<br>_±_.038|_._<br>_±_.006|_._<br>_±_.036|_._<br>_±_.037|_._<br>_±_.043|_._<br>_±_.037|_._<br>_±_.041|_._<br>_±_.045|_._<br>_±_.009|_._<br>_±_.000|
|**l**<br>TISCH2|Withinstudy|**662**<sup>***</sup>|–|–|–|–|–|–|_·_|356|457|844|000|
|**ica**<br>||_._<br>_±_.014||||||||_._<br>_±_.014|_._<br>_±_.014|_._<br>_±_.007|_._<br>_±_.000|
|**lin**|Cross study|_._**587**<sup>**</sup><br>|–|–|–|–|–|–|_·_|_._283<br>|_._287<br>|_._837<br>|_._000<br>|
|**C**||_±_.015||||||||_±_.013|_±_.009|_±_.007|_±_.000|



79 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.16** _|_ **DE Spearman LFC across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|_._**708**<sup>***</sup><br>_±_.012|_._640<br>_±_.012|_·_|_·_|_._249<br>_±_.024|_._254<br>_±_.026|_._655<br>_±_.015|_._219<br>_±_.029|_._253<br>_±_.019|_._544<br>_±_.016|_._927<br>_±_.006|_−._035<br>_±_.011|
||Unseen pert.|_._**612**<sup>***</sup>|_._425|_·_|_·_|–|–|–|_._135|_._294|_._262|_._939|_−._022|
|||_±_.017|_±_.018||||||_±_.031|_±_.020|_±_.015|_±_.003|_±_.011|
||Unseen mechanism|_._**626**<sup>***</sup>|_._491|_·_|_·_|–|–|–|_._175|_._306|_._331|_._943|_−._017|
|||_±_.012|_±_.017||||||_±_.023|_±_.017|_±_.014|_±_.004|_±_.011|
|**l**|Unseen cell line|_._**686**<sup>ns</sup><br>|_._468<br>|_·_|_·_|_._090<br>|_._096<br>|_._666<br>|_._096<br>|_._268<br>|_._527<br>|_._928<br>|_−._016<br>|
|**ca**||_±_.009|_±_.012|||_±_.016|_±_.016|_±_.013|_±_.012|_±_.013|_±_.016|_±_.004|_±_.008|
|**mi**<br>EmeraldBay|Unseen pert./cell|_._**720**<sup>***</sup>|_._461|_·_|_·_|_._308|_._310|_._510|_−._005|_._084|_._417|_._929|_−._022|
|**e**||_±_.020|_±_.039|||_±_.049|_±_.051|_±_.043|_±_.042|_±_.052|_±_.031|_±_.007|_±_.039|
|**Ch**|Unseen pert.|_._**573**<sup>***</sup><br>|_._369<br>|_·_|_·_|–|–|–|_−._049<br>|_._049<br>|_._177<br>|_._875<br>|_−._060<br>|
|||_±_.021|_±_.032||||||_±_.034|_±_.030|_±_.018|_±_.009|_±_.015|
||Unseen mechanism|_._**455**<sup>*</sup><br>_±_.066|_._416<br>_±_.051|_·_|_·_|–|–|–|_._237<br>_±_.057|_−._013<br>_±_.057|_._218<br>_±_.047|_._915<br>_±_.013|_._008<br>_±_.058|
||Unseencellline|**671**<sup>ns</sup>|565|_·_|_·_|278|279|404|048|042|350|946|_−._105|
|||_._<br>_±_.018|_._<br>_±_.033|||_._<br>_±_.047|_._<br>_±_.053|_._<br>_±_.048|_._<br>_±_.051|_._<br>_±_.049|_._<br>_±_.024|_._<br>_±_.005|_±_.023|
|SciPlex|Unseen pert./cell|_._**684**<sup>***</sup><br>|_._227<br>|_·_|_·_|_._275<br>|_−._026<br>|_−._028<br>|_−._008<br>|_._182<br>|_._198<br>|_._855<br>|_−._120<br>|
|||_±_.025|_±_.043|||_±_.037|_±_.042|_±_.036|_±_.047|_±_.035|_±_.043|_±_.030|_±_.034|
||Unseen pert.|**647**<sup>***</sup>|297|_·_|_·_|–|–|–|042|115|318|844|_−_053|
|||_._<br>_±_.037|_._<br>_±_.038||||||_._<br>_±_.048|_._<br>_±_.039|_._<br>_±_.039|_._<br>_±_.031|_._<br>_±_.036|
||Unseen mechanism|_._**605**<sup>*</sup><br>_±_.075|_._282<br>_±_.058|_·_|_·_|–|–|–|_._094<br>_±_.126|_._008<br>_±_.099|_._335<br>_±_.064|_._849<br>_±_.081|_._019<br>_±_.084|
|L1000|Unseen pert./cell|500<sup>ns</sup>|451|_·_|_·_|_·_|_·_|**522**|319|043|411|952|_−._042|
|||_._<br>_±_.021|_._<br>_±_.025|||||_._<br>_±_.022|_._<br>_±_.018|_._<br>_±_.022|_._<br>_±_.024|_._<br>_±_.003|_±_.025|
||Unseen pert.|_._**274**<sup>ns</sup><br>|_._262<br>|_·_|_·_|–|–|–|_._248<br>|_._021<br>|_._138<br>|_._951<br>|_−._037<br>|
|||_±_.026|_±_.018||||||_±_.019|_±_.019<br>|_±_.026<br>|_±_.007|_±_.020<br>|
||Unseencellline|_._206<sup>ns</sup>|_._121|_·_|_·_|_·_|_·_|_._**206**|_._071|_−._103|_._229|_._982|_−._139|
|||_±_.110|_±_.086|||||_±_.107|_±_.074|_±_.091|_±_.098|_±_.003|_±_.036|
|Nadig/Repl.|HepG2<br>|_._**656**<sup>***</sup><br>_±_.011<br>|_._572<br>_±_.011<br>|_._446<br>_±_.011|_._506<br>_±_.015<br>|–|–|–|_._047<br>_±_.013|_−._157<br>_±_.017<br>|_._626<br>_±_.013<br><br>|_._840<br>_±_.010|_−._228<br>_±_.018<br>|
||Jurkat|_._**515**<sup>ns</sup>|_._417|_._283|_._481|–|–|–|_._008|_−._198|_._405|_._810|_−._220|
|||_±_.019|_±_.029|_±_.017|_±_.036||||_±_.022|_±_.019|_±_.018|_±_.009|_±_.013|
|**tic**|K562|_._534<sup>ns</sup>|_._532|_._378|_._**606**|–|–|–|_−._115|_−._131|_._461|_._786|_−._210|
|**e**||_±_.015|_±_.015|_±_.014|_±_.022||||_±_.016|_±_.019|_±_.015|_±_.011|_±_.013|
|**Gen**|RPE1|_._**595**<sup>ns</sup><br>_±_.012|_._594<br>_±_.009|_._422<br>_±_.010|_._469<br>_±_.020|–|–|–|_._060<br>_±_.015|_−._179<br>_±_.015|_._557<br>_±_.013|_._813<br>_±_.009|_−._263<br>_±_.015|
|VCC|Unseen gene KD|**367**<sup>**</sup>|086|107|299|–|–|–|_−._051|_−._119|225|891|_−._114|
|||_._<br>_±_.018|_._<br>_±_.009|_._<br>_±_.012|_._<br>_±_.025||||_±_.013|_±_.013|_._<br>_±_.013|_._<br>_±_.010|_±_.012|
|Norman|Both genes seen|**642**<sup>ns</sup>|580|455|134|–|–|–|175|045|434|960|_−._020|
|||_._<br>_±_.030|_._<br>_±_.030|_._<br>_±_.022|_._<br>_±_.039||||_._<br>_±_.017|_._<br>_±_.024|_._<br>_±_.046|_._<br>_±_.004|_±_.023|
||One gene seen|_._499<sup>ns</sup>|_._**549**|_._434|_._390|–|–|–|_._124|_−._111|_._383|_._843|_−._155|
|||_±_.012|_±_.014|_±_.015|_±_.023||||_±_.012|_±_.012|_±_.019|_±_.014|_±_.013|
||Both genes unseen|_._625<sup>ns</sup>|_._**680**|_._614|_._266|–|–|–|_._162|_._105|_._557|_._949|_−._021|
|||_±_.022|_±_.035|_±_.027|_±_.085||||_±_.024|_±_.019|_±_.033|_±_.015|_±_.041|
|Parse PBMC|<sup>Unseen pert./cell</sup>|_._598<sup>ns</sup>|_._584|_._496|_−._018|_._187|_._314|_._**618**|_._084|_−._003|_._482|_._943|_−._022|
|||_±_.023|_±_.035|_±_.040|_±_.014|_±_.034|_±_.036|_±_.019|_±_.034|_±_.028|_±_.026|_±_.005|_±_.028|
||Unseen pert.|_._435<sup>ns</sup>|_._**558**|_._496|_−._006|–|–|–|_._146|_._009|_._198|_._940|_−._078|
|||_±_026|_±_031|_±_038|_±_015||||_±_031|_±_026|_±_028|_±_007|_±_025|
|**ine**|Unseen donor|.<br>_._520<sup>ns</sup>|.<br>_._**530**|.<br>_._367|.<br>_−._026|_._276|_._303|_._469|.<br>_._097|.<br>_._019|.<br>_._468|.<br>_._954|.<br>_−._009|
|**k**||_±_.033|_±_.037|_±_.045|_±_.016|_±_.037|_±_.037|_±_.034|_±_.037|_±_.032|_±_.030|_±_.004|_±_.032|
|**yto**|Unseen cell type|_._587<sup>ns</sup>|_._**658**|_._496|_−._008|_._304|_._348|_._543|_._180|_._010|_._524|_._945|_−._026|
|**C**||_±_.021|_±_.030|_±_.037|_±_.016|_±_.036|_±_.032|_±_.023|_±_.033|_±_.028|_±_.026|_±_.006|_±_.023|
|Dong PBMC|Unseen pert./cell|_._948|_._554|_._321|_._819|_._468|_._539|_._**966**|_._616|_._815|_._519|_._988|_−._286|
|||_±_.014|_±_.388|_±_.332|_±_.049|_±_.367|_±_.385|_±_.009|_±_.101|_±_.048|_±_.380|_±_.004|_±_.185|
||Unseen pert.|_._**808**<sup>ns</sup><br>_±_.071|_._788<br>_±_.052|_._433<br>_±_.076|_._559<br>_±_.088|–|–|–|_._545<br>_±_.060|_._489<br>_±_.061|_._608<br>_±_.109|_._982<br>_±_.002|_._021<br>_±_.082|
||Unseen donor|_._**868**<sup>*</sup>|_._699|_._343|_._669|_._688|_._749|_._845|_._503|_._517|_._686|_._979|_−._089|
|||_±_.026|_±_.108|_±_.088|_±_.100|_±_.050|_±_.029|_±_.028|_±_.049|_±_.097|_±_.105|_±_.006|_±_.082|
||Unseen cell type|_._**731**<sup>*</sup>|_._693|_._445|_._684|_._397|_._235|_._687|_._127|_._441|_._644|_._980|_−._155|
|||_±_.064|_±_.058|_±_.065|_±_.082|_±_.079|_±_.108|_±_.064|_±_.070|_±_.076|_±_.081|_±_.003|_±_.068|
|**l**<br>TISCH2|Withinstud|**633**<sup>ns</sup>|–|–|–|–|–|–||322|336|923|003|
|**ica**<br>|y|_._<br>_±_.020|||||||_·_|_._<br>_±_.024|_._<br>_±_.021|_._<br>_±_.006|_._<br>_±_.016|
|**lin**|Cross study|_._**352**<sup>ns</sup><br>|–|–|–|–|–|–|_·_|_._326<br>|_._069<br>|_._901<br>|_._000<br>|
|**C**||_±_.028||||||||_±_.027|_±_.019|_±_.013|_±_.019|



80 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.17** _|_ **DEG MMD (** _𝑘_ = 20 **) across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. Lower values are better; bold marks the lowest value, and the test asks whether CG is lower than the strongest competing method. A blank entry means no score was produced. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS **|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist **|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|**0**_._**073**<sup>***</sup><br>_±_0.016|1_._093<br>_±_0.053|_·_|_·_|0_._153<br>_±_0.025|0_._173<br>_±_0.024|0_._143<br>_±_0.029|1_._105<br>_±_0.057|0_._296<br>_±_0.031|0_._107<br>_±_0.015|0_._008<br>_±_0.001|0_._269<br>_±_0.028|
||Unseen pert.|**0**_._**214**<sup>***</sup><br>_±_0.035|1_._236<br>_±_0.055|_·_|_·_|–|–|–|1_._240<br>_±_0.055|0_._404<br>_±_0.046|0_._237<br>_±_0.035|0_._007<br>_±_0.001|0_._280<br>_±_0.032|
||Unseen mechanism|**0**_._**394**<sup>***</sup><br>_±_0.075|1_._505<br>_±_0.112|_·_|_·_|–|–|–|1_._462<br>_±_0.108|0_._555<br>_±_0.067|0_._452<br>_±_0.086|0_._008<br>_±_0.001|0_._531<br>_±_0.079|
|**al**|Unseen cell line|**0**_._**147**<sup>ns</sup><br>_±_0.011|1_._598<br>_±_0.039|_·_|_·_|0_._626<br>_±_0.022|0_._627<br>_±_0.022|0_._157<br>_±_0.014|1_._705<br>_±_0.026|0_._449<br>_±_0.015|0_._148<br>_±_0.015|0_._007<br>_±_0.000|0_._337<br>_±_0.019|
|**emic**<br>EmeraldBay|Unseen pert./cell|0_._093<br>_±_0.013|1_._305<br>_±_0.071|_·_|_·_|0_._112<br>_±_0.009|0_._098<br>_±_0.011|**0**_._**084**<br>_±_0.016|1_._241<br>_±_0.133|0_._192<br>_±_0.015|0_._087<br>_±_0.021|0_._022<br>_±_0.002|0_._146<br>_±_0.027|
|**h**|Unseenpert.|**0126**|1177|_·_|_·_|–|–|–|1149|0188|0127|0018|0141|
|**C**||_._<br>_±_0015|_._<br>_±_0047||||||_._<br>_±_0140|_._<br>_±_0033|_._<br>_±_0013|_._<br>_±_000|_._<br>_±_0008|
||Unseen mechanism|.<br>**0**_._**154**<br>_±_0.017|.<br>1_._306<br>_±_0.015|_·_|_·_|–|–|–|.<br>1_._492<br>_±_0.101|.<br>0_._259<br>_±_0.070|.<br>0_._146<br>_±_0.036|.<br>0_._020<br>_±_0.000|.<br><br>0_._179<br>_±_0.042|
||Unseen cell line|**0**_._**130**<sup>***</sup><br>_±_0.014|1_._300<br>_±_0.030|_·_|_·_|0_._340<br>_±_0.017|0_._282<br>_±_0.021|0_._390<br>_±_0.090|1_._275<br>_±_0.032|0_._288<br>_±_0.014|0_._131<br>_±_0.016|0_._022<br>_±_0.001|0_._202<br>_±_0.017|
|SciPlex|Unseen pert./cell|**0**_._**138**<sup>***</sup>|1_._124|_·_|_·_|0_._458|0_._291|0_._207|1_._173|0_._365|0_._180|0_._018|0_._187|
|||_±_0.010|_±_0.046|||_±_0.016|_±_0.016|_±_0.030|_±_0.050|_±_0.017|_±_0.014|_±_0.001|_±_0.015|
||Unseen pert.|**0**_._**147**<sup>***</sup><br>_±_0.014<br>|1_._163<br>_±_0.050|_·_|_·_|–|–|–|1_._218<br>_±_0.058|0_._398<br>_±_0.020|0_._177<br>_±_0.017|0_._017<br>_±_0.001|0_._191<br>_±_0.018|
||Unseen mechanism|**0**_._**197**<sup>***</sup><br>_±_0.062|1_._227<br>_±_0.122|_·_|_·_|–|–|–|1_._335<br>_±_0.139|0_._449<br>_±_0.064|0_._218<br>_±_0.069|0_._017<br>_±_0.002|0_._229<br>_±_0.070|
|L1000|Unseen pert./cell|**3**_._**892**<sup>***</sup><br>_±_0.069<br>|5_._026<br>_±_0.057|_·_|_·_|_·_|_·_|4_._094<br>_±_0.072|5_._167<br>_±_0.053|4_._294<br>_±_0.071|4_._076<br>_±_0.071|2_._118<br>_±_0.114|4_._346<br>_±_0.071|
||Unseen pert.|**3**_._**235**<sup>***</sup><br>_±_0.063|4_._548<br>_±_0.054|_·_|_·_|–|–|–|4_._618<br>_±_0.050|3_._548<br>_±_0.067|3_._472<br>_±_0.067|1_._569<br>_±_0.098|3_._576<br>_±_0.067|
||Unseen cell line|**5**_._**598**<sup>***</sup><br>_±_0.087|6_._578<br>_±_0.063|_·_|_·_|_·_|_·_|5_._679<br>_±_0.087|6_._425<br>_±_0.061|5_._759<br>_±_0.086|5_._783<br>_±_0.083|4_._007<br>_±_0.197|5_._899<br>_±_0.082|
|Nadig/Repl.|HepG2|**0**_._**488**<sup>***</sup><br>_±_0.021<br>|1_._910<br>_±_0.027|0_._802<br>_±_0.030|4_._207<br>_±_0.062|–|–|–|2_._236<br>_±_0.051|0_._856<br>_±_0.033|0_._689<br>_±_0.030|0_._079<br>_±_0.005|0_._994<br>_±_0.036|
|**c**|Jurkat|**0**_._**357**<sup>***</sup><br>_±_0.021|2_._202<br>_±_0.038|0_._545<br>_±_0.023|4_._497<br>_±_0.054|–|–|–|1_._688<br>_±_0.046|0_._578<br>_±_0.029|0_._459<br>_±_0.025|0_._044<br>_±_0.003|0_._583<br>_±_0.027|
|**neti**|K562|**0**_._**330**<sup>***</sup><br>_±_0.013|2_._070<br>_±_0.040|0_._501<br>_±_0.019|4_._590<br>_±_0.065|–|–|–|2_._136<br>_±_0.067|0_._576<br>_±_0.017|0_._416<br>_±_0.019|0_._034<br>_±_0.002|0_._520<br>_±_0.021|
|**Ge**|RPE1|**0**_._**497**<sup>***</sup>|2_._063|0_._875|3_._993|–|–|–|2_._195|0_._830|0_._578|0_._078|0_._922|
|||_±_0.021|_±_0.029|_±_0.031|_±_0.044||||_±_0.033|_±_0.028|_±_0.025|_±_0.005|_±_0.032|
|VCC|Unseen gene KD|**0**_._**662**<sup>***</sup>|2_._400<br>|0_._838|4_._677|–|–|–|3_._136|0_._844<br>|0_._789|0_._010|0_._805|
|||_±_0.035|_±_0.048|_±_0.039|_±_0.050||||_±_0.052|_±_0.040|_±_0.039|_±_0.002|_±_0.039|
|Norman|Both genes seen|**0**_._**302**<sup>***</sup><br>_±_0.030|1_._487<br>_±_0.066|0_._554<br>_±_0.048|4_._368<br>_±_0.071|–|–|–|2_._431<br>_±_0.068|0_._576<br>_±_0.037|0_._399<br>_±_0.039|0_._016<br>_±_0.002|0_._639<br>_±_0.050|
||One gene seen|**0**_._**393**<sup>***</sup><br>|1_._403<br>|0_._522<br>|4_._255<br>|–|–|–|2_._464<br>|0_._629<br>|0_._415<br>|0_._029<br>|0_._598<br>|
|||_±_0.017|_±_0.031|_±_0.023|_±_0.055||||_±_0.047|_±_0.020|_±_0.017|_±_0.002|_±_0.026|
||Both genes unseen|**0**_._**370**<sup>**</sup><br>_±_0.024|1_._349<br>_±_0.083|0_._485<br>_±_0.049|4_._456<br>_±_0.062|–|–|–|2_._502<br>_±_0.143|0_._679<br>_±_0.038|0_._474<br>_±_0.042|0_._039<br>_±_0.009|0_._620<br>_±_0.043|
|Parse PBMC|<sup>Unseen pert./cell</sup>|0_._162<sup>ns</sup><br>_±_0.009|0_._959<br>_±_0.020|2_._006<br>_±_0.027|4_._006<br>_±_0.035|0_._496<br>_±_0.030|0_._450<br>_±_0.035|**0**_._**117**<br>_±_0.008|2_._181<br>_±_0.035|0_._276<br>_±_0.011|0_._142<br>_±_0.013|0_._028<br>_±_0.000|0_._208<br>_±_0.021|
|**e**|Unseen pert.|**0**_._**172**<sup>***</sup><br>_±_0.010|0_._991<br>_±_0.021|2_._008<br>_±_0.022|3_._912<br>_±_0.033|–|–|–|2_._166<br>_±_0.027|0_._265<br>_±_0.012|0_._153<br>_±_0.011|0_._029<br>_±_0.001|0_._162<br>_±_0.011|
|**n**|Unseendonor|**0125**<sup>ns</sup>|0877|1866|4035|0502|0433|0125|1696|0261|0134|0028|0189|
|**oki**||_._<br>_±_0.008|_._<br>_±_0.018|_._<br>_±_0.032|_._<br>_±_0.032|_._<br>_±_0.028|_._<br>_±_0.024|_._<br>_±_0.011|_._<br>_±_0.024|_._<br>_±_0.010|_._<br>_±_0.011|_._<br>_±_0.000|_._<br>_±_0.019|
|**t**|Unseen cell type|**0**_._**095**<sup>ns</sup>|0_._916|1_._971|3_._881|0_._410|0_._273|0_._109|1_._827|0_._228|0_._118|0_._028|0_._178|
|**Cy**<br>||_±_0.005|_±_0.017|_±_0.025|_±_0.032|_±_0.027|_±_0.015|_±_0.009|_±_0.034|_±_0.008|_±_0.009|_±_0.000|_±_0.018|
|Dong PBMC|Unseen pert./cell|0_._491<sup>ns</sup>|1_._038|0_._725|4_._403|0_._428|**0**_._**413**|0_._658|1_._717|0_._530|0_._406|0_._056|0_._860|
|||_±_0097|_±_0090|_±_0085|_±_0169|_±_0087|_±_0101|_±_0074|_±_0224|_±_0113|_±_0059|_±_0014|_±_0110|
||Unseen pert.|.<br>**0**_._**288**<sup>ns</sup><br>_±_0042|.<br>1_._224<br>_±_0074|.<br>0_._692<br>_±_0078|.<br>3_._709<br>_±_0183|.<br>–|.<br>–|.<br>–|.<br>1_._518<br>_±_0082|.<br>0_._586<br>_±_0069|.<br>0_._412<br>_±_0065|.<br>0_._045<br>_±_0008|.<br><br>0_._785<br>_±_0094|
||Unseen donor|.<br>0_._482<sup>ns</sup>|.<br>1_._124|.<br>0_._843|.<br>4_._542|0_._618|0_._511|**0**_._**441**|.<br>1_._710|.<br>0_._703|.<br>0_._468|.<br>0_._046|.<br>0_._985|
|||_±_0.097|_±_0.089|_±_0.084|_±_0.084|_±_0.101|_±_0.109|_±_0.086|_±_0.117|_±_0.103|_±_0.100|_±_0.005|_±_0.101|
||Unseen cell type|0_._221<sup>ns</sup><br>|0_._983<br>|0_._544<br>|4_._402<br>|0_._392<br>|0_._356<br>|**0**_._**203**<br>|1_._724<br>|0_._525<br>|0_._200<br>|0_._022<br>|0_._664<br>|
|||_±_0.025|_±_0.051|_±_0.058|_±_0.148|_±_0.027|_±_0.024|_±_0.019|_±_0.074|_±_0.043|_±_0.016|_±_0.001|_±_0.079|
|**ical**<br>TISCH2|Within study|**0**_._**972**<sup>***</sup><br>_±_0.055|–|–|–|–|–|–|_·_|1_._108<br>_±_0.054|1_._104<br>_±_0.059|0_._290<br>_±_0.047|1_._311<br>_±_0.059|
|**n**|Crossstudy|0999<sup>ns</sup>|–|–|–|–|–|–|_·_|**0916**|0897|0128|0904|
|**Cli**||_._<br>_±_0.047||||||||_._<br>_±_0.044|_._<br>_±_0.049|_._<br>_±_0.033|_._<br>_±_0.049|



81 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.18** _|_ **DEG MMD (** _𝑘_ = 100 **) across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. Lower values are better; bold marks the lowest value, and the test asks whether CG is lower than the strongest competing method. A blank entry means no score was produced. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist **|**MLP **|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|**0**_._**056**<sup>***</sup><br>_±_0.010|0_._892<br>_±_0.039|_·_|_·_|0_._113<br>_±_0.014|0_._128<br>_±_0.013|0_._090<br>_±_0.015|0_._904<br>_±_0.041|0_._233<br>_±_0.016|0_._077<br>_±_0.008|0_._007<br>_±_0.001|0_._159<br>_±_0.016|
||Unseen pert.|**0**_._**126**<sup>***</sup><br>_±_0.019|1_._003<br>_±_0.036|_·_|_·_|–|–|–|0_._997<br>_±_0.036|0_._288<br>_±_0.028|0_._141<br>_±_0.016|0_._006<br>_±_0.001|0_._169<br>_±_0.020|
||Unseen mechanism|**0**_._**248**<sup>***</sup><br>_±_0.047|1_._214<br>_±_0.085|_·_|_·_|–|–|–|1_._198<br>_±_0.084|0_._395<br>_±_0.042|0_._294<br>_±_0.059|0_._007<br>_±_0.001|0_._335<br>_±_0.056|
|**l**|Unseen cell line|**0**_._**106**<sup>*</sup><br>|1_._487<br>|_·_|_·_|0_._572<br>|0_._576<br>|0_._115<br>|1_._579<br>|0_._368<br>|0_._108<br>|0_._007<br>|0_._207<br>|
|**ca**||_±_0.007|_±_0.033|||_±_0.017|_±_0.017|_±_0.009|_±_0.019|_±_0.011|_±_0.010|_±_0.000|_±_0.014|
|**mi**<br>EmeraldBay|Unseen pert./cell|0_._072<br>|1_._204<br>|_·_|_·_|0_._091<br>|0_._090<br>|**0**_._**067**<br>|1_._173<br>|0_._163<br>|0_._079<br>|0_._020<br>|0_._118<br>|
|**e**||_±_0.010|_±_0.092|||_±_0.012|_±_0.014|_±_0.014|_±_0.119|_±_0.013|_±_0.017|_±_0.002|_±_0.024|
|**Ch**|Unseen pert.|**0**_._**087**<br>_±_0.010|1_._099<br>_±_0.050|_·_|_·_|–|–|–|1_._191<br>_±_0.073|0_._163<br>_±_0.022|0_._093<br>_±_0.011|0_._017<br>_±_0.001|0_._100<br>_±_0.009|
||Unseen mechanism|**0**_._**106**<br>_±_0.005|1_._184<br>_±_0.023|_·_|_·_|–|–|–|1_._373<br>_±_0.030|0_._223<br>_±_0.005|0_._113<br>_±_0.025|0_._018<br>_±_0.001|0_._131<br>_±_0.028|
||Unseen cell line|**0**_._**104**<sup>***</sup><br>_±_0.012|1_._210<br>_±_0.022|_·_|_·_|0_._304<br>_±_0.012|0_._247<br>_±_0.014|0_._350<br>_±_0.086|1_._214<br>_±_0.024|0_._243<br>_±_0.011|0_._111<br>_±_0.013|0_._021<br>_±_0.001|0_._154<br>_±_0.014|
|SciPlex|Unseen pert./cell|**0**_._**105**<sup>***</sup><br>_±_0.007|0_._959<br>_±_0.039|_·_|_·_|0_._394<br>_±_0.010|0_._231<br>_±_0.010|0_._153<br>_±_0.026|1_._009<br>_±_0.037|0_._327<br>_±_0.012|0_._130<br>_±_0.009|0_._017<br>_±_0.001|0_._134<br>_±_0.011|
||Unseen pert.|**0**_._**106**<sup>***</sup><br>_±_0.009|1_._014<br>_±_0.040|_·_|_·_|–|–|–|1_._032<br>_±_0.039|0_._367<br>_±_0.015|0_._124<br>_±_0.011|0_._016<br>_±_0.001|0_._134<br>_±_0.012|
||Unseen mechanism<br>|**0**_._**138**<sup>***</sup><br>_±_0.039|1_._059<br>_±_0.093|_·_|_·_|–|–|–|1_._108<br>_±_0.091|0_._400<br>_±_0.044|0_._144<br>_±_0.043|0_._015<br>_±_0.001|0_._151<br>_±_0.044|
|L1000|Unseen pert./cell|**3**_._**703**<sup>***</sup><br>_±_0.067|4_._809<br>_±_0.055|_·_|_·_|_·_|_·_|3_._911<br>_±_0.070|4_._963<br>_±_0.051|4_._044<br>_±_0.069|3_._871<br>_±_0.069|2_._113<br>_±_0.114|4_._099<br>_±_0.069|
||Unseen pert.|**3**_._**068**<sup>***</sup><br>_±_0.062|4_._372<br>_±_0.053|_·_|_·_|–|–|–|4_._437<br>_±_0.048|3_._330<br>_±_0.065|3_._263<br>_±_0.064|1_._563<br>_±_0.098|3_._357<br>_±_0.065|
||Unseen cell line|**5**_._**328**<sup>***</sup><br>_±_0.084|6_._450<br>_±_0.062|_·_|_·_|_·_|_·_|5_._391<br>_±_0.084|6_._254<br>_±_0.058|5_._441<br>_±_0.084|5_._476<br>_±_0.080|4_._014<br>_±_0.197|5_._569<br>_±_0.080|
|Nadig/Repl.|HepG2|**0**_._**403**<sup>***</sup><br>_±_0.017<br>|2_._009<br>_±_0.028|0_._640<br>_±_0.025|4_._141<br>_±_0.047|–|–|–|2_._398<br>_±_0.031|0_._673<br>_±_0.026|0_._538<br>_±_0.025|0_._082<br>_±_0.005|0_._804<br>_±_0.031|
||Jurkat|**0**_._**277**<sup>***</sup>|2_._202|0_._398|4_._372|–|–|–|1_._771|0_._453|0_._327|0_._045|0_._412|
|**c**||_±_0.014|_±_0.029|_±_0.019|_±_0.040||||_±_0.025|_±_0.021|_±_0.020|_±_0.004|_±_0.021|
|**ti**|K562|**0**_._**245**<sup>***</sup>|2_._016|0_._351|4_._444|–|–|–|2_._128|0_._462|0_._292|0_._035|0_._368|
|**ne**||_±_0.009<br>|_±_0.029|_±_0.013|_±_0.047||||_±_0.041|_±_0.015|_±_0.014|_±_0.002|_±_0.016|
|**Ge**|RPE1|**0**_._**406**<sup>***</sup>|2_._217|0_._657|4_._154|–|–|–|2_._381|0_._674|0_._455|0_._080|0_._727|
|||_±_0.015|_±_0.024|_±_0.024|_±_0.036||||_±_0.027|_±_0.023|_±_0.019|_±_0.005|_±_0.027|
|VCC|Unseen gene KD|**0**_._**335**<sup>***</sup><br>_±_0.025|1_._880<br>_±_0.043|0_._414<br>_±_0.031|4_._681<br>_±_0.038|–|–|–|3_._031<br>_±_0.036|0_._427<br>_±_0.031|0_._385<br>_±_0.029|0_._010<br>_±_0.001|0_._398<br>_±_0.030|
|Norman|Both genes seen|**0**_._**226**<sup>**</sup><br>_±_0.019|1_._169<br>_±_0.046|0_._316<br>_±_0.030|4_._358<br>_±_0.056|–|–|–|2_._433<br>_±_0.043|0_._436<br>_±_0.028|0_._238<br>_±_0.020|0_._015<br>_±_0.002|0_._378<br>_±_0.034|
||One gene seen|**0**_._**263**<sup>***</sup>|1_._190|0_._340|4_._251|–|–|–|2_._483|0_._476|0_._269|0_._028|0_._393|
|||_±_0.012|_±_0.023|_±_0.017|_±_0.046||||_±_0.025|_±_0.016|_±_0.013|_±_0.002|_±_0.020|
||Both genes unseen|**0**_._**266**<sup>**</sup><br>_±_0.016|1_._283<br>_±_0.053|0_._341<br>_±_0.028|4_._290<br>_±_0.059|–|–|–|2_._482<br>_±_0.058|0_._523<br>_±_0.027|0_._333<br>_±_0.024|0_._040<br>_±_0.010|0_._451<br>_±_0.024|
|Parse PBMC|<sup>Unseen pert./cell</sup>|0_._114<sup>ns</sup><br>_±_0.006|0_._938<br>_±_0.017|1_._959<br>_±_0.025|3_._767<br>_±_0.032|0_._408<br>_±_0.026|0_._381<br>_±_0.033|**0**_._**089**<br>_±_0.004|2_._175<br>_±_0.028|0_._231<br>_±_0.008|0_._113<br>_±_0.008|0_._028<br>_±_0.000|0_._147<br>_±_0.014|
|**e**|Unseen pert.|**0**_._**123**<sup>***</sup><br>_±_0.006|0_._966<br>_±_0.018|1_._946<br>_±_0.020|3_._712<br>_±_0.027|–|–|–|2_._154<br>_±_0.022|0_._222<br>_±_0.008|0_._112<br>_±_0.007|0_._029<br>_±_0.000|0_._117<br>_±_0.007|
|**n**|Unseendonor|0100<sup>ns</sup>|0827|1784|3772|0425|0352|**0098**|1684|0217|0107|0028|0134|
|**oki**||_._<br>_±_0.005|_._<br>_±_0.013|_._<br>_±_0.026|_._<br>_±_0.028|_._<br>_±_0.025|_._<br>_±_0.019|_._<br>_±_0.006|_._<br>_±_0.018|_._<br>_±_0.007|_._<br>_±_0.006|_._<br>_±_0.000|_._<br>_±_0.011|
|**t**|Unseen cell type|**0079**<sup>ns</sup>|0887|1895|3661|0314|0207|0088|1815|0190|0096|0029|0128|
|**Cy**||_._<br>_±_0.003|_._<br>_±_0.013|_._<br>_±_0.021|_._<br>_±_0.027|_._<br>_±_0.018|_._<br>_±_0.009|_._<br>_±_0.005|_._<br>_±_0.029|_._<br>_±_0.005|_._<br>_±_0.005|_._<br>_±_0.000|_._<br>_±_0.012|
|Dong PBMC|Unseen pert./cell|0_._421<sup>ns</sup>|0_._962|0_._467|3_._950|0_._391|**0**_._**367**|0_._399|1_._795|0_._432|0_._326|0_._052|0_._546|
|||_±_0.078|_±_0.082|_±_0.035|_±_0.157|_±_0.076|_±_0.084|_±_0.036|_±_0.074|_±_0.078|_±_0.066|_±_0.012|_±_0.042|
||Unseen pert.|**0257**<sup>ns</sup>|1055|0476|3453|–|–|–|1597|0428|0327|0044|0512|
|||_._<br>_±_0034|_._<br>_±_0059|_._<br>_±_0058|_._<br>_±_0154||||_._<br>_±_0064|_._<br>_±_0048|_._<br>_±_0050|_._<br>_±_0007|_._<br>_±_0065|
||Unseen donor|.<br>0_._389<sup>ns</sup>|.<br>0_._974|.<br>0_._555|.<br>4_._219|0_._538|0_._523|**0**_._**327**|.<br>2_._002|.<br>0_._604|.<br>0_._348|.<br>0_._044|.<br>0_._624|
|||_±_0.097|_±_0.076|_±_0.080|_±_0.080|_±_0.097|_±_0.121|_±_0.088|_±_0.040|_±_0.090|_±_0.093|_±_0.005|_±_0.086|
||Unseen cell type|0_._180<sup>ns</sup>|0_._909|0_._306|4_._075|0_._331|0_._354|**0**_._**134**|1_._921|0_._421|0_._134|0_._021|0_._367|
|||_±_0.018|_±_0.032|_±_0.028|_±_0.132|_±_0.021|_±_0.034|_±_0.010|_±_0.056|_±_0.030|_±_0.009|_±_0.001|_±_0.042|
|**ical**<br>TISCH2|Within study|**0**_._**820**<sup>***</sup><br>_±_0.052|–|–|–|–|–|–|_·_|0_._988<br>_±_0.052|0_._968<br>_±_0.057|0_._283<br>_±_0.046|1_._089<br>_±_0.057|
|**lin**|Cross study|0_._751<sup>ns</sup>|–|–|–|–|–|–|_·_|**0**_._**734**|0_._725|0_._123|0_._729|
|**C**||_±_0.044||||||||_±_0.041|_±_0.047|_±_0.032|_±_0.047|



82 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.19** _|_ **DEG 1-Wasserstein distance (** _𝑘_ = 20 **) across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. Lower values are better; bold marks the lowest value, and the test asks whether CG is lower than the strongest competing method. A blank entry means no score was produced. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist**|**MLP**|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|**1**_._**020**<sup>***</sup><br>_±_0.043|1_._198<br>_±_0.057|_·_|_·_|1_._230<br>_±_0.061|1_._242<br>_±_0.072|1_._157<br>_±_0.056|1_._207<br>_±_0.061|1_._568<br>_±_0.061|1_._158<br>_±_0.044|0_._374<br>_±_0.015|1_._376<br>_±_0.057|
||Unseen pert.|**1**_._**247**<sup>*</sup><br>_±_0.060|1_._306<br>_±_0.056|_·_|_·_|–|–|–|1_._312<br>_±_0.054|1_._830<br>_±_0.106|1_._336<br>_±_0.059|0_._376<br>_±_0.010|1_._380<br>_±_0.053|
||Unseen mechanism|**1**_._**516**<sup>ns</sup><br>_±_0.110|1_._555<br>_±_0.106|_·_|_·_|–|–|–|1_._520<br>_±_0.103|1_._968<br>_±_0.077|1_._626<br>_±_0.124|0_._378<br>_±_0.007|1_._734<br>_±_0.117|
||Unseen cell line|**1**_._**145**<sup>ns</sup>|1_._811|_·_|_·_|1_._667|1_._631|1_._148|1_._709|1_._927|1_._155|0_._356|1_._411|
|**l**||_±_0.024|_±_0.038|||_±_0.027|_±_0.026|_±_0.027|_±_0.029|_±_0.031|_±_0.027|_±_0.005|_±_0.034|
|**ica**<br>EmeraldBay|Unseen pert./cell|**1**_._**724**|1_._809|_·_|_·_|1_._847|1_._892|1_._812|1_._956|1_._992|1_._809|0_._690|1_._943|
|**em**||_±_0.199|_±_0.200|||_±_0.210|_±_0.182|_±_0.208|_±_0.268|_±_0.257|_±_0.208|_±_0.050|_±_0.242|
|**Ch**|Unseen pert.|1_._850<br>_±_0151|**1**_._**784**<br>_±_0135|_·_|_·_|–|–|–|1_._933<br>_±_0190|2_._048<br>_±_0159|1_._927<br>_±_0156|0_._659<br>_±_0023|1_._957<br>_±_0147|
||Unseen mechanism|.<br>2_._089<br>_±_0.113|.<br>**2**_._**040**<br>_±_0.203|_·_|_·_|–|–|–|.<br>2_._440<br>_±_0.358|.<br>2_._445<br>_±_0.080|.<br>2_._128<br>_±_0.090|.<br><br>0_._719<br>_±_0.079|.<br>2_._201<br>_±_0.089|
||Unseen cell line|**1**_._**645**<sup>***</sup><br>_±_0.050|1_._821<br>_±_0.055|_·_|_·_|2_._001<br>_±_0.050|1_._914<br>_±_0.049|1_._843<br>_±_0.079|1_._937<br>_±_0.063|2_._136<br>_±_0.055|1_._681<br>_±_0.050|0_._597<br>_±_0.013|1_._820<br>_±_0.056|
|SciPlex|Unseen pert./cell|**1**_._**055**<sup>***</sup><br>_±_0.042|1_._302<br>_±_0.058|_·_|_·_|1_._576<br>_±_0.061|1_._290<br>_±_0.052|1_._163<br>_±_0.056|1_._220<br>_±_0.047|1_._446<br>_±_0.060|1_._123<br>_±_0.049|0_._363<br>_±_0.013|1_._144<br>_±_0.051|
||Unseen pert.|**1**_._**119**<sup>***</sup>|1_._346|_·_|_·_|–|–|–|1_._290|1_._538|1_._163|0_._364|1_._187|
|||_±_0.046|_±_0.061||||||_±_0.060|_±_0.066|_±_0.054|_±_0.014|_±_0.056|
||Unseen mechanism|**1**_._**181**<sup>**</sup><br>_±_0.139|1_._377<br>_±_0.157|_·_|_·_|–|–|–|1_._346<br>_±_0.141|1_._626<br>_±_0.168|1_._204<br>_±_0.149|0_._358<br>_±_0.027|1_._224<br>_±_0.153|
|L1000|Unseen pert./cell|**18**_._**885**<sup>***</sup><br>_±_0.175|23_._764<br>_±_0.174|_·_|_·_|_·_|_·_|21_._577<br>_±_0.302|23_._764<br>_±_0.174|25_._519<br>_±_0.232|22_._024<br>_±_0.199|13_._211<br>_±_0.670|26_._372<br>_±_0.227|
||Unseen pert.|**18**_._**835**<sup>***</sup><br>_±_0.185|24_._267<br>_±_0.155|_·_|_·_|–|–|–|22_._695<br>_±_0.152|23_._816<br>_±_0.201|22_._527<br>_±_0.197|10_._226<br>_±_0.568|24_._153<br>_±_0.198|
||Unseen cell line|**23**_._**312**<sup>***</sup><br>_±_0.433|28_._242<br>_±_0.282|_·_|_·_|_·_|_·_|24_._149<br>_±_0.470|25_._204<br>_±_0.317|25_._556<br>_±_0.431|23_._882<br>_±_0.460|23_._793<br>_±_1.178|25_._353<br>_±_0.444|
|Nadig/Repl.|HepG2|**2**_._**634**<sup>ns</sup><br>_±_0.052|2_._754<br>_±_0.071|2_._893<br>_±_0.060|9_._715<br>_±_0.323|–|–|–|3_._412<br>_±_0.117|3_._312<br>_±_0.070|2_._947<br>_±_0.059|0_._827<br>_±_0.021|3_._762<br>_±_0.082|
||Jurkat|**2**_._**429**<sup>***</sup><br>_±_0.065|3_._123<br>_±_0.092|2_._609<br>_±_0.064|11_._396<br>_±_0.331|–|–|–|3_._009<br>_±_0.100|2_._707<br>_±_0.068|2_._564<br>_±_0.064|0_._790<br>_±_0.023|2_._874<br>_±_0.069|
|**netic**|K562|**2**_._**417**<sup>*</sup><br>_±_0.064|2_._898<br>_±_0.090|2_._494<br>_±_0.068|12_._236<br>_±_0.396|–|–|–|3_._836<br>_±_0.169|4_._234<br>_±_0.145|2_._509<br>_±_0.067|0_._745<br>_±_0.018|2_._751<br>_±_0.069|
|**Ge**|RPE1|**2**_._**533**<sup>***</sup><br>_±_0.051|2_._824<br>_±_0.065|2_._842<br>_±_0.056|8_._572<br>_±_0.252|–|–|–|3_._157<br>_±_0.080|3_._217<br>_±_0.066|2_._722<br>_±_0.056|0_._800<br>_±_0.019|3_._709<br>_±_0.074|
|VCC|Unseen gene KD|**3335**<sup>***</sup>|3470|3442|12678|–|–|–|5288|3483|3425|0748|3470|
|||_._<br>_±_0.117|_._<br>_±_0.120|_._<br>_±_0.122|_._<br>_±_0.371||||_._<br>_±_0.164|_._<br>_±_0.123|_._<br>_±_0.122|_._<br>_±_0.020|_._<br>_±_0.125|
|Norman|Both genes seen|**2**_._**874**<sup>**</sup><br>_±_0.115|3_._459<br>_±_0.207|3_._362<br>_±_0.170|11_._781<br>_±_0.557|–|–|–|5_._353<br>_±_0.244|4_._720<br>_±_0.216|3_._070<br>_±_0.148|0_._884<br>_±_0.032|3_._835<br>_±_0.223|
||One gene seen|**2**_._**745**<sup>***</sup><br>_±_0.065|2_._999<br>_±_0.091|2_._934<br>_±_0.080|10_._784<br>_±_0.363|–|–|–|4_._981<br>_±_0.143|4_._104<br>_±_0.114|2_._774<br>_±_0.070|0_._837<br>_±_0.017|3_._304<br>_±_0.104|
||Both genes unseen|**2**_._**589**<sup>ns</sup><br>_±_0.224|2_._795<br>_±_0.251|2_._664<br>_±_0.214|11_._412<br>_±_0.753|–|–|–|4_._816<br>_±_0.405|4_._115<br>_±_0.436|2_._770<br>_±_0.239|0_._808<br>_±_0.039|3_._143<br>_±_0.273|
|Parse PBMC|<sup>Unseen pert./cell</sup>|**6**_._**073**<sup>ns</sup><br>_±_0.112|6_._394<br>_±_0.125|6_._739<br>_±_0.144|14_._248<br>_±_0.306|8_._365<br>_±_0.234|8_._211<br>_±_0.207|6_._110<br>_±_0.119|6_._611<br>_±_0.158|6_._796<br>_±_0.122|6_._176<br>_±_0.145|2_._193<br>_±_0.044|6_._723<br>_±_0.195|
||Unseen pert.|**6273**<sup>ns</sup>|6449|6458|13269|–|–|–|6346|6584|6124|2198|6223|
|||_._<br>_±_0122|_._<br>_±_0134|_._<br>_±_0120|_._<br>_±_0275||||_._<br>_±_0130|_._<br>_±_0130|_._<br>_±_0146|_._<br>_±_0046|_._<br>_±_0150|
|**ine**|Unseendonor|.<br>**5**_._**832**<sup>***</sup>|.<br>6_._541|.<br>6_._814|.<br>14_._422|8_._387|7_._923|6_._036|.<br>6_._693|.<br>6_._783|.<br>6_._034|.<br>2_._188|.<br>6_._486|
|**ok**||_±_0.119|_±_0.137|_±_0.137|_±_0.303|_±_0.205|_±_0.196|_±_0.133|_±_0.144|_±_0.130|_±_0.132|_±_0.046|_±_0.184|
|**yt**|Unseen cell type|**5**_._**864**<sup>***</sup>|6_._179|6_._859|13_._480|8_._056|7_._397|6_._204|6_._595|6_._704|6_._176|2_._283|6_._667|
|**C**||_±_0.093|_±_0.089|_±_0.121|_±_0.283|_±_0.227|_±_0.156|_±_0.116|_±_0.118|_±_0.094|_±_0.114|_±_0.040|_±_0.165|
|Dong PBMC|Unseen pert./cell|2979<sup>ns</sup>|**2431**|3207|10555|2792|2450|3066|2907|3021|2352|0753|3536|
|||_._<br>_±_0061|_._<br>_±_0203|_._<br>_±_0352|_._<br>_±_1079|_._<br>_±_0128|_._<br>_±_0132|_._<br>_±_0316|_._<br>_±_0307|_._<br>_±_0077|_._<br>_±_0146|_._<br>_±_0075|_._<br>_±_0482|
||Unseen pert.|.<br>**2**_._**557**<sup>ns</sup>|.<br>3_._074|.<br>3_._347|.<br>8_._111|.<br>–|.<br>–|.<br>–|.<br>2_._841|.<br>3_._559|.<br>2_._676|.<br>0_._778|.<br>3_._706|
|||_±_0115|_±_0291|_±_0276|_±_0800||||_±_0230|_±_0299|_±_0255|_±_0046|_±_0366|
||Unseen donor|.<br>2_._553<sup>ns</sup><br>_±_0.083|.<br>2_._405<br>_±_0.087|.<br>3_._067<br>_±_0.133|.<br>10_._841<br>_±_0.587|2_._880<br>_±_0.113|2_._321<br>_±_0.043|**2**_._**258**<br>_±_0.047|.<br>2_._855<br>_±_0.184|.<br>3_._257<br>_±_0.140|.<br>2_._276<br>_±_0.038|.<br><br>0_._705<br>_±_0.047|.<br>3_._438<br>_±_0.163|
||Unseen cell type|2_._970<sup>ns</sup><br>_±_0.162|2_._633<br>_±_0.154|2_._957<br>_±_0.165|11_._530<br>_±_0.706|2_._787<br>_±_0.093|2_._478<br>_±_0.085|**2**_._**185**<br>_±_0.070|3_._291<br>_±_0.177|3_._379<br>_±_0.166|2_._178<br>_±_0.072|0_._841<br>_±_0.029|3_._357<br>_±_0.236|
|**ical**<br>TISCH2|Within study|**6**_._**569**<sup>***</sup><br>_±_0.090|–|–|–|–|–|–|_·_|9_._142<br>_±_0.110|7_._219<br>_±_0.092|2_._057<br>_±_0.063|8_._490<br>_±_0.103|
|**lin**|Cross study|**8**_._**665**<sup>ns</sup>|–|–|–|–|–|–|_·_|9_._601|8_._322|1_._911|8_._429|
|**C**||_±_0.169||||||||_±_0.168|_±_0.109|_±_0.052|_±_0.114|



83 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.20** _|_ **DEG 1-Wasserstein distance (** _𝑘_ = 100 **) across all benchmark settings.** Values are means over held-out perturbation–cell line pairs; the smaller number beneath is the s.e.m. The best method in each setting is in bold. Superscripts on CG give a one-sided Wilcoxon signed-rank test against the strongest competing method in that setting, paired by perturbation and cell line, with Benjamini–Hochberg correction across the settings of this metric (<sup>***</sup> _𝑞<_ 0 _._ 001;<sup>**</sup> _𝑞<_ 0 _._ 01;<sup>*</sup> _𝑞<_ 0 _._ 05; ns, not significant); no mark is shown where fewer than six paired observations were available. CG, CellGemma; SE600M, STATE-SE 600M; Rhaist, Rhaister; C2S, C2S-Scale 27B. Reference baselines (italics): MS, mean shift; UB, upper bound; CC, control cell. –, not applicable to the model architecture; _·_ , perturbation modality not supported by the model. Lower values are better; bold marks the lowest value, and the test asks whether CG is lower than the strongest competing method. A blank entry means no score was produced. 

|**Dataset**|**Split**|**CG**|**TxPert **|**GEARS**|**scGPT **|**Tx1-3B **|**SE600M**|**Rhaist **|**MLP**|**C2S**|_MS_|_UB_|_CC_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Tahoe-100M|<sup>Unseen pert./cell</sup>|2_._181<sup>ns</sup><br>_±_0.077|**2**_._**178**<br>_±_0.082|_·_|_·_|2_._491<br>_±_0.096|2_._474<br>_±_0.109|2_._321<br>_±_0.086|2_._186<br>_±_0.085|3_._072<br>_±_0.086|2_._354<br>_±_0.071|0_._799<br>_±_0.031|2_._566<br>_±_0.087|
||Unseen pert.|2_._480<sup>ns</sup><br>_±_0.086|2_._341<br>_±_0.070|_·_|_·_|–|–|–|**2**_._**320**<br>_±_0.068|3_._368<br>_±_0.124|2_._563<br>_±_0.076|0_._819<br>_±_0.023|2_._632<br>_±_0.074|
||Unseen mechanism|2_._878<sup>ns</sup><br>_±_0.154|2_._738<br>_±_0.158|_·_|_·_|–|–|–|**2**_._**714**<br>_±_0.159|3_._675<br>_±_0.120|3_._048<br>_±_0.192|0_._825<br>_±_0.018|3_._153<br>_±_0.187|
||Unseencellline|2407<sup>ns</sup>|3477|_·_|_·_|3384|3285|**2378**|3319|3754|2403|0776|2650|
|**al**||_._<br>_±_0.040|_._<br>_±_0.059|||_._<br>_±_0.039|_._<br>_±_0.036|_._<br>_±_0.043|_._<br>_±_0.040|_._<br>_±_0.038|_._<br>_±_0.041|_._<br>_±_0.010|_._<br>_±_0.052|
|**mic**<br>EmeraldBay|Unseen pert./cell|3_._747<br>_±_0.354|**3**_._**450**<br>_±_0.420|_·_|_·_|4_._004<br>_±_0.380|4_._075<br>_±_0.371|3_._894<br>_±_0.369|3_._722<br>_±_0.479|4_._224<br>_±_0.436|3_._887<br>_±_0.374|1_._490<br>_±_0.104|4_._058<br>_±_0.419|
|**he**|Unseenpert.|3725|**3292**|_·_|_·_|–|–|–|3706|4110|3866|1354|3895|
|**C**||_._<br>_±_0374|_._<br>_±_0347||||||_._<br>_±_0396|_._<br>_±_0404|_._<br>_±_0388|_._<br>_±_0086|_._<br>_±_0385|
||Unseen mechanism|.<br>4_._060|.<br>**3**_._**615**|_·_|_·_|–|–|–|.<br>4_._177|.<br>4_._595|.<br>4_._120|.<br>1_._388|.<br>4_._190|
|||_±_0.130|_±_0.134||||||_±_0.248|_±_0.189|_±_0.096|_±_0.106|_±_0.093|
||Unseen cell line|3_._521<sup>ns</sup><br>_±_0.092|**3**_._**466**<br>_±_0.087|_·_|_·_|4_._162<br>_±_0.087|4_._035<br>_±_0.085|3_._835<br>_±_0.141|3_._735<br>_±_0.103|4_._360<br>_±_0.097|3_._559<br>_±_0.087|1_._274<br>_±_0.026|3_._717<br>_±_0.095|
|SciPlex|Unseen pert./cell|**2**_._**179**<sup>ns</sup><br>_±_0.067|2_._317<br>_±_0.084|_·_|_·_|3_._144<br>_±_0.098|2_._604<br>_±_0.082|2_._301<br>_±_0.086|2_._204<br>_±_0.070|2_._875<br>_±_0.095|2_._229<br>_±_0.074|0_._761<br>_±_0.024|2_._258<br>_±_0.078|
||Unseen pert.|2_._272<sup>ns</sup><br>_±_0.072|2_._409<br>_±_0.085|_·_|_·_|–|–|–|**2**_._**267**<br>_±_0.076|3_._059<br>_±_0.101|2_._292<br>_±_0.079|0_._762<br>_±_0.024|2_._321<br>_±_0.081|
||Unseen mechanism|2_._395<sup>ns</sup><br>_±_0.190|2_._490<br>_±_0.200|_·_|_·_|–|–|–|**2**_._**372**<br>_±_0.180|3_._204<br>_±_0.229|2_._369<br>_±_0.200|0_._759<br>_±_0.042|2_._390<br>_±_0.204|
|L1000|Unseen pert./cell|**35**_._**988**<sup>***</sup><br>_±_0.302|45_._499<br>_±_0.317|_·_|_·_|_·_|_·_|41_._555<br>_±_0.661|45_._088<br>_±_0.269|46_._443<br>_±_0.388|41_._307<br>_±_0.346|29_._077<br>_±_1.502|47_._987<br>_±_0.396|
||Unseen pert.|**35**_._**905**<sup>***</sup><br>_±_0.328|47_._286<br>_±_0.302|_·_|_·_|–|–|–|43_._405<br>_±_0.247|43_._715<br>_±_0.347|41_._470<br>_±_0.341|22_._392<br>_±_1.277|44_._228<br>_±_0.347|
||Unseen cell line|**42**_._**490**<sup>***</sup><br>_±_0.778|56_._962<br>_±_0.523|_·_|_·_|_·_|_·_|43_._749<br>_±_0.866|49_._097<br>_±_0.544|45_._633<br>_±_0.767|42_._931<br>_±_0.817|53_._724<br>_±_2.656|45_._186<br>_±_0.796|
|Nadig/Repl.|HepG2|**6**_._**258**<sup>*</sup><br>_±_0.090|6_._515<br>_±_0.136|6_._733<br>_±_0.111|20_._826<br>_±_0.548|–|–|–|8_._029<br>_±_0.167|7_._529<br>_±_0.125|6_._772<br>_±_0.107|2_._037<br>_±_0.043|8_._394<br>_±_0.151|
||Jurkat|**5**_._**874**<sup>*</sup><br>_±_0.092|6_._939<br>_±_0.150|5_._981<br>_±_0.107|23_._676<br>_±_0.569|–|–|–|6_._739<br>_±_0.117|6_._174<br>_±_0.114|5_._895<br>_±_0.100|2_._012<br>_±_0.053|6_._336<br>_±_0.114|
|**ic**|K562|5625<sup>ns</sup>|6087|**5585**|24617|–|–|–|7892|9215|5618|1878|5985|
|**et**||_._<br>_±_0.087|_._<br>_±_0.125|_._<br>_±_0.091|_._<br>_±_0.674||||_._<br>_±_0.219|_._<br>_±_0.281|_._<br>_±_0.090|_._<br>_±_0.037|_._<br>_±_0.096|
|**en**|RPE1|**5**_._**898**<sup>***</sup>|6_._739|6_._496|20_._569|–|–|–|7_._628|7_._242|6_._299|1_._946|8_._039|
|**G**||_±_0.075|_±_0.108|_±_0.099|_±_0.478||||_±_0.147|_±_0.118|_±_0.093|_±_0.037|_±_0.142|
|VCC|Unseen gene KD|6177<sup>ns</sup>|**5647**|6057|27638|–|–|–|10745|6126|6038|1921|6108|
|||_._<br>_±_0.158|_._<br>_±_0.179|_._<br>_±_0.174|_._<br>_±_0.653||||_._<br>_±_0.256|_._<br>_±_0.177|_._<br>_±_0.173|_._<br>_±_0.043|_._<br>_±_0.178|
|Norman|Both genes seen|6_._031<sup>ns</sup>|**5**_._**694**|6_._137|24_._031|–|–|–|10_._094|9_._355|5_._872|1_._981|6_._660|
|||_±_0.131|_±_0.238|_±_0.209|_±_0.826||||_±_0.339|_±_0.343|_±_0.155|_±_0.056|_±_0.264|
||One gene seen|5_._740<sup>ns</sup>|**5**_._**488**|5_._917|22_._737|–|–|–|9_._979|8_._592|5_._688|1_._933|6_._364|
|||_±_0.097|_±_0.132|_±_0.128|_±_0.631||||_±_0.189|_±_0.198|_±_0.108|_±_0.035|_±_0.153|
||Both genes unseen|5_._888<sup>ns</sup><br>_±_0.248|**5**_._**660**<br>_±_0.249|5_._937<br>_±_0.246|22_._824<br>_±_0.939|–|–|–|10_._119<br>_±_0.537|8_._838<br>_±_0.500|6_._029<br>_±_0.248|2_._020<br>_±_0.069|6_._627<br>_±_0.261|
|Parse PBMC|<sup>Unseen pert./cell</sup>|15_._425<sup>ns</sup><br>_±_0.245|14_._388<br>_±_0.231|14_._707<br>_±_0.248|27_._733<br>_±_0.594|18_._531<br>_±_0.362|18_._567<br>_±_0.336|15_._574<br>_±_0.253|**14**_._**331**<br>_±_0.258|16_._586<br>_±_0.245|15_._664<br>_±_0.278|5_._569<br>_±_0.107|16_._301<br>_±_0.329|
||Unseen pert.|15_._603<sup>ns</sup><br>0243|14_._233<br>0231|14_._179<br>0211|26_._282<br>0484|–|–|–|**13**_._**778**<br>0226|16_._195<br>0241|15_._380<br>0271|5_._555<br>0109|15_._525<br>0276|
|**ine**|Unseen donor|_±_.<br>14_._935<sup>ns</sup>|_±_.<br>14_._438|_±_.<br>14_._601|_±_.<br>27_._484|18_._588|17_._725|15_._223|_±_.<br>**14**_._**267**|_±_.<br><br>16_._297|_±_.<br>15_._196|_±_.<br><br>5_._486|_±_.<br>15_._711|
|**k**||_±_0.249|_±_0.236|_±_0.239|_±_0.585|_±_0.333|_±_0.318|_±_0.270|_±_0.240|_±_0.258|_±_0.265|_±_0.103|_±_0.325|
|**to**|Unseen cell type|15_._453<sup>ns</sup>|**13**_._**742**|14_._815|26_._308|17_._924|17_._062|15_._945|14_._118|16_._555|15_._855|5_._776|16_._447|
|**y**||_±_0.174|_±_0.169|_±_0.205|_±_0.512|_±_0.316|_±_0.230|_±_0.203|_±_0.201|_±_0.167|_±_0.199|_±_0.083|_±_0.256|
|**C**<br>Dong PBMC|Unseen pert./cell|6_._158<sup>ns</sup>|**4**_._**526**|5_._722|17_._384|5_._513|5_._130|5_._511|5_._813|5_._982|4_._989|1_._655|6_._002|
|||_±_0.332|_±_0.408|_±_0.547|_±_2.035|_±_0.280|_±_0.340|_±_0.520|_±_0.452|_±_0.271|_±_0.386|_±_0.208|_±_0.679|
||Unseen pert.|5_._566<sup>ns</sup><br>_±_0192|**5**_._**499**<br>_±_0480|6_._080<br>_±_0409|14_._304<br>_±_1288|–|–|–|5_._762<br>_±_0391|6_._500<br>_±_0403|5_._440<br>_±_0359|1_._730<br>_±_0106|6_._354<br>_±_0484|
||Unseen donor|.<br>5_._221<sup>ns</sup><br>_±_0.168|.<br>**4**_._**485**<br>_±_0.151|.<br>5_._379<br>_±_0.198|.<br>18_._969<br>_±_1.076|5_._593<br>_±_0.180|5_._139<br>_±_0.104|4_._623<br>_±_0.114|.<br>6_._366<br>_±_0.264|.<br>6_._263<br>_±_0.234|.<br>4_._625<br>_±_0.103|.<br>1_._527<br>_±_0.108|.<br>5_._662<br>_±_0.227|
||Unseencellte|24<sup>ns</sup>|47|47|211|||**41**|7117|2|44|14|1|
||yp|6_._5<br>_±_0.328|_._99<br>_±_0.254|5_._9<br>_±_0.238|0_._0<br>_±_1.217|5_._653<br>_±_0.184|5_._385<br>_±_0.183|_._**86**<br>_±_0.163|_._<br>_±_0.324|6_._63<br>_±_0.269|_._89<br>_±_0.166|_._98<br>_±_0.077|5_._89<br>_±_0.321|
|**ical**<br>TISCH2|Within study|**13**_._**199**<sup>***</sup><br>_±_0.137|–|–|–|–|–|–|_·_|17_._854<br>_±_0.178|14_._452<br>_±_0.144|4_._601<br>_±_0.128|15_._912<br>_±_0.160|
|**lin**|Cross study|**15**_._**826**<sup>ns</sup>|–|–|–|–|–|–|_·_|17_._896|15_._795|4_._365|15_._960|
|**C**||_±_0.234||||||||_±_0.247|_±_0.173|_±_0.103|_±_0.176|



84 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 

**Table A.21** _|_ **Top 10 target–drug concordance leads in the GPNMB virtual screening cascade.** Candidates are ranked by _𝑆_ comb ( _−_ log10 harmonic mean of normalized genetic and post-filter compound ranks; higher = stronger concordance), alongside paired ranks ( _𝑟_ KD _/ 𝑟_ Drug), mean predicted LFC, peak replicate _𝑍_ -scores, and 48 h flow cytometry outcome. For compounds with multiple database-annotated targets, the highest-ranking matched target is listed. 

|**Rank**|**Compound**|**Target**|_𝑟_**KD**_/_|_𝑟_**Drug**|**LFCKD**|_𝑍_**KD**|**LFCDrug**|_𝑍_**Drug**|_𝑆_**comb**|**Status**|
|---|---|---|---|---|---|---|---|---|---|---|
|**1**|**NVP-BHG712**|**EPHA2**|**1**/|**883**|**0.17**|**4.91**|**3.67**|**1.32**|**4.00**|**Hit (3/3)**|
|**2**|**Tesaglitazar**|**PPARA**|**7**/|**165**|**0.04**|**4.91**|**4.10**|**5.67**|**3.15**|**No shift**|
|**3**|**TGX-221**|**PIK3CB**|**46**/|**670**|**0.17**|**0.96**|**4.78**|**5.25**|**2.34**|**No shift**|
|4|Prednisone|NR3C1|51 /|107|0.02|0.96|3.27|3.02|2.30|Not tested|
|5|GO-6976|PRKD1|69 /|492|0.01|4.91|3.64|3.57|2.16|Not tested|
|6|GS-9973|SYK|113 /|137|0.13|1.49|4.44|9.37|1.97|Not tested|
|**7**|**Marimastat**|**MMP2**|**145**/|**419**|**0.06**|**0.96**|**3.03**|**0.42**|**1.85**|**Hit (B-CPAP)**|
|**8**|**DMH-1**|**BMPR1B**|**183**/|**141**|**0.06**|**1.04**|**3.89**|**1.12**|**1.77**|**Hit (B-CPAP)**|
|9|Tazarotene|RARB|227 /|118|0.01|0.96|4.20|0.90|1.69|Not tested|
|10|FR-180204|MAPK3|378 /|203|0.00|0.05|2.31|0.05|1.47|Not tested|



#### **A.3.5. Additional Results on GPNMB Modulators for CAR T Cell Therapy** 

Beyond the top ten target–drug concordance leads (Table A.21), additional compounds reviewed during filtering and curation were excluded prior to testing due to DepMap PRISM/GDSC pantoxicity or pan-essential targets ( _e.g._ , BMS-387032, pyroxamide, mevastatin, tubastatin A), controlled or discontinued status ( _e.g._ , bretazenil, eszopiclone, ocinaplon, ZD-7155), CNS off-target activity ( _e.g._ , iloperidone, deserpidine), target redundancy (LDN-193189, sharing BMP type I receptor coverage with DMH-1), or lack of an annotated protein target ( _e.g._ , helianthoside B, ligustilide). Among tested compounds, crystal violet (gentian violet) was excluded during quality control after cell-free controls showed direct optical absorbance overlap in the flow cytometry detection channel. 

Across the flow cytometry validation and co-culture assays in B-CPAP, IHH-4, and TPC-1, Figure A.12 shows the 48 h single-dose surface GPNMB screen across all five prospectively tested compounds (NVP-BHG712, marimastat, DMH-1, tesaglitazar, and TGX-221). Full multi-line concentration–response titrations and stacked replicate flow cytometry distributions for the three active compounds (NVP-BHG712, DMH-1, and marimastat) are shown individually in Figures A.13 to A.15. Finally, Figures A.16 to A.18 detail the complete 72 h real-time co-culture trajectories (including untransduced T cell controls across every drug condition), full 2 _×_ 4 GFP fluorescence microscopy grids, and two-donor endpoint tumor area comparisons in B-CPAP, IHH-4, and TPC-1, respectively. 

85 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
B-CPAP IHH-4 TPC-1<br>Vehicle R1<br>Vehicle R2<br>NVP-BHG712 R1<br>NVP-BHG712 R2<br>Marimastat R1<br>Marimastat R2<br>DMH-1 R1<br>DMH-1 R2<br>Tesaglitazar R1<br>Tesaglitazar R2<br>TGX-221 R1<br>TGX-221 R2<br>GPNMB<br>3<br>2<br>1<br>0<br>Vehicle NVP-BHG712Marimastat DMH-1TesaglitazarTGX-221 Vehicle NVP-BHG712Marimastat DMH-1TesaglitazarTGX-221 Vehicle NVP-BHG712Marimastat DMH-1TesaglitazarTGX-221<br>(vs. vehicle)<br>Relative GPNMB MFI<br><!-- End of picture text -->

**Figure A.12** _|_ **Single-dose 48 h surface GPNMB flow cytometry screen across B-CPAP, IHH-4, and TPC-1.** Stacked replicate (R1, R2) 256-bin cell-surface GPNMB flow cytometry histograms (top) and relative GPNMB MFI bar charts normalized to matched DMSO vehicle control (bottom; dashed line indicates 1 _._ 0; bars show mean _±_ s.d. across _𝑛_ = 2 replicates, open circles) following 48 h treatment with vehicle, NVP-BHG712 (2 _._ 5 _𝜇_ M, EPHA2), marimastat (20 _𝜇_ M, MMP2), DMH-1 (10 _𝜇_ M, BMP type I receptors / BMPR1B), tesaglitazar (100 _𝜇_ M, PPARA), or TGX-221 (2 _𝜇_ M, PIK3CB) across B-CPAP, IHH-4, and TPC-1 cells. 

86 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
B-CPAP IHH-4 TPC-1<br>Vehicle R1<br>Vehicle R2<br>0.31 μM R1<br>0.31 μM R2<br>0.63 μM R1<br>0.63 μM R2<br>1.25 μM R1<br>1.25 μM R2<br>2.5 μM R1<br>2.5 μM R2<br>5 μM R1<br>5 μM R2<br>GPNMB<br>300<br>200<br>100<br>0<br>Vehicle 0.31 0.63 1.25 2.5 5 Vehicle 0.31 0.63 1.25 2.5 5 Vehicle 0.31 0.63 1.25 2.5 5<br>NVP-BHG712 (μM) NVP-BHG712 (μM) NVP-BHG712 (μM)<br>Intensity (A.U.)<br>GPNMB Median Fluorescence<br><!-- End of picture text -->

**Figure A.13** _|_ **Multi-line 48 h concentration–response flow cytometry titration of NVP-BHG712.** Concentration–response titration of the EPHA2 inhibitor NVP-BHG712 (vehicle, 0 _._ 31 _,_ 0 _._ 63 _,_ 1 _._ 25 _,_ 2 _._ 5 _,_ and 5 _𝜇_ M) across B-CPAP, IHH-4, and TPC-1. Top, stacked replicate (R1, R2) 256-bin surface GPNMB histograms; bottom, GPNMB median fluorescence intensity (MFI; bars show mean _±_ s.d. across _𝑛_ = 2 replicates; open circles indicate individual replicates). NVP-BHG712 drives concentration-dependent surface GPNMB induction across all three lines, peaking at 1 _._ 25 _𝜇_ M in B-CPAP (1 _._ 84 _×_ vehicle) and 5 _𝜇_ M in IHH-4 (2 _._ 10 _×_ ) and TPC-1 (2 _._ 00 _×_ ). 

87 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
B-CPAP IHH-4 TPC-1<br>Vehicle R1<br>Vehicle R2<br>1 μM R1<br>1 μM R2<br>5 μM R1<br>5 μM R2<br>10 μM R1<br>10 μM R2<br>20 μM R1<br>20 μM R2<br>GPNMB<br>200<br>100<br>0<br>Vehicle 1 5 10 20 Vehicle 1 5 10 20 Vehicle 1 5 10 20<br>DMH-1 (μM) DMH-1 (μM) DMH-1 (μM)<br>Intensity (A.U.)<br>GPNMB Median Fluorescence<br><!-- End of picture text -->

**Figure A.14** _|_ **Multi-line 48 h concentration–response flow cytometry titration of DMH-1.** Concentration–response titration of the BMP type I receptor inhibitor DMH-1 (vehicle, 1 _,_ 5 _,_ 10 _,_ and 20 _𝜇_ M) across B-CPAP, IHH-4, and TPC-1. Top, stacked replicate (R1, R2) 256-bin surface GPNMB histograms; bottom, GPNMB median fluorescence intensity (MFI; bars show mean _±_ s.d. across _𝑛_ = 2 replicates; open circles indicate individual replicates). DMH-1 produces a selective, dose-dependent increase in surface GPNMB in B-CPAP (peaking at 1 _._ 52 _×_ at 20 _𝜇_ M) with minimal induction in IHH-4 (1 _._ 23 _×_ ) or TPC-1 (1 _._ 15 _×_ ). 

88 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
B-CPAP IHH-4 TPC-1<br>Vehicle R1<br>Vehicle R2<br>20 μM R1<br>20 μM R2<br>50 μM R1<br>50 μM R2<br>GPNMB<br>200<br>100<br>0<br>Vehicle 20 50 Vehicle 20 50 Vehicle 20 50<br>Marimastat (μM) Marimastat (μM) Marimastat (μM)<br>Intensity (A.U.)<br>GPNMB Median Fluorescence<br><!-- End of picture text -->

**Figure A.15** _|_ **Multi-line 48 h concentration–response flow cytometry titration of marimastat.** Concentration–response titration of the metalloproteinase inhibitor marimastat (vehicle, 20 _,_ and 50 _𝜇_ M) across B-CPAP, IHH-4, and TPC-1, showing stacked replicate (R1, R2) 256-bin surface GPNMB histograms (top) and GPNMB median fluorescence intensity (MFI) bar charts (bottom; bars show mean _±_ s.d. across _𝑛_ = 2 replicates; open circles indicate individual replicates). Marimastat increases surface GPNMB in B-CPAP in a concentration-dependent manner (up to 1 _._ 50 _×_ at 50 _𝜇_ M), with modest change in TPC-1 (1 _._ 23 _×_ ) and no increase in IHH-4 (1 _._ 06 _×_ at 20 _𝜇_ M; 0 _._ 85 _×_ at 50 _𝜇_ M). 

89 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
B-CPAP UTD GPNMB CAR<br>Vehicle NVP-BHG712 Marimastat DMH-1 Vehicle NVP-BHG712 Marimastat DMH-1<br>125 125 125 125 125<br>100 100 100 100 100<br>75 75 75 75 75<br>50 50 50 50 50<br>25 25 25 25 25<br>0 0 0 0 0<br>0 24 48 72 0 24 48 72 0 24 48 72 0 24 48 72 0 24 48 72<br>Time (h) Time (h) Time (h) Time (h) Time (h)<br>48.7 h 125 Donor 578 Donor 675<br>100<br>75<br>50<br>25<br>0<br>Vehicle NVP-BHG712 Marimastat DMH-1<br>Tumor area (%) Tumor area (%)<br>UTD<br>Tumor area (%)<br>GPNMB CAR<br><!-- End of picture text -->

**Figure A.16** _|_ **Real-time co-culture kinetics, untransduced T cell controls, and GFP fluorescence microscopy for GPNMB CAR T cell killing in B-CPAP.** B-CPAP cells were pretreated for 48 h with DMSO vehicle, NVP-BHG712 (2 _._ 5 _𝜇_ M), marimastat (20 _𝜇_ M), or DMH-1 (10 _𝜇_ M) prior to co-culture with untransduced control T cells (UTD, dashed gray curves) or GPNMB CAR T cells (solid dark or drug-colored curves). **(Top left)** Per-drug 0–72 h tumor area trajectories (%, mean _±_ s.d. across Donors 578 and 675) comparing UTD versus GPNMB CAR T cells. **(Bottom left)** Representative 2 _×_ 4 GFP fluorescence microscopy grid (UTD top row, GPNMB CAR bottom row across all four drug conditions) at 48 _._ 7 h. **(Top right)** Overlaid GPNMB CAR T cell trajectories across all four drug treatments. **(Bottom right)** Endpoint GPNMB CAR tumor area at 48 _._ 7 h (%; bars show two-donor mean _±_ s.d., with individual values for Donor 578 [circles] and Donor 675 [squares]). Pretreatment with NVP-BHG712 (8 _._ 8%), DMH-1 (52 _._ 2%), and marimastat (59 _._ 2%) each enhanced GPNMB CAR T cell killing relative to vehicle (80 _._ 5%) without inducing non-specific UTD T cell toxicity (100 _._ 8–109 _._ 4%). 

90 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
IHH-4 UTD GPNMB CAR<br>Vehicle NVP-BHG712 Marimastat DMH-1 Vehicle NVP-BHG712 Marimastat DMH-1<br>300 500 250 300 300<br>400 200<br>200 200 200<br>300 150<br>200 100<br>100 100 100<br>100 50<br>0 0 0 0 0<br>0 24 48 72 0 24 48 72 0 24 48 72 0 24 48 72 0 24 48 72<br>Time (h) Time (h) Time (h) Time (h) Time (h)<br>48.5 h 300 Donor 578 Donor 675<br>200<br>100<br>0<br>Vehicle NVP-BHG712 Marimastat DMH-1<br>Tumor area (%) Tumor area (%)<br>UTD<br>Tumor area (%)<br>GPNMB CAR<br><!-- End of picture text -->

**Figure A.17** _|_ **Real-time co-culture kinetics, untransduced T cell controls, and GFP fluorescence microscopy for GPNMB CAR T cell killing in IHH-4.** IHH-4 cells were pretreated for 48 h with DMSO vehicle, NVP-BHG712 (2 _._ 5 _𝜇_ M), marimastat (20 _𝜇_ M), or DMH-1 (10 _𝜇_ M) prior to co-culture with untransduced control T cells (UTD, dashed gray curves) or GPNMB CAR T cells (solid dark or drug-colored curves). **(Top left)** Per-drug 0–72 h tumor area trajectories (%, mean _±_ s.d. across Donors 578 and 675) comparing UTD versus GPNMB CAR T cells. **(Bottom left)** Representative 2 _×_ 4 GFP fluorescence microscopy grid (UTD top row, GPNMB CAR bottom row across all four drug conditions) at 48 _._ 5 h. **(Top right)** Overlaid GPNMB CAR T cell trajectories across all four drug treatments. **(Bottom right)** Endpoint GPNMB CAR tumor area at 48 _._ 5 h (%; bars show two-donor mean _±_ s.d., with individual values for Donor 578 [circles] and Donor 675 [squares]). Whereas vehicle-treated IHH-4 cells were completely resistant to GPNMB CAR T cells (225 _._ 2% _vs._ 180 _._ 6% in UTD), NVP-BHG712 pretreatment sensitized IHH-4 cells to robust CAR T cell cytolysis (62 _._ 0% CAR tumor area _vs._ 332 _._ 2% in matched NVP-BHG712 + UTD controls). 

91 

Predicting Transcriptional Responses to Diverse Perturbations with CellGemma 



<!-- Start of picture text -->
TPC-1 UTD GPNMB CAR<br>Vehicle NVP-BHG712 Marimastat DMH-1 Vehicle NVP-BHG712 Marimastat DMH-1<br>125 125 125 125 125<br>100 100 100 100 100<br>75 75 75 75 75<br>50 50 50 50 50<br>25 25 25 25 25<br>0 0 0 0 0<br>0 24 48 72 0 24 48 72 0 24 48 72 0 24 48 72 0 24 48 72<br>Time (h) Time (h) Time (h) Time (h) Time (h)<br>49.2 h 125 Donor 578 Donor 675<br>100<br>75<br>50<br>25<br>0<br>Vehicle NVP-BHG712 Marimastat DMH-1<br>Tumor area (%) Tumor area (%)<br>UTD<br>Tumor area (%)<br>GPNMB CAR<br><!-- End of picture text -->

**Figure A.18** _|_ **Real-time co-culture kinetics, untransduced T cell controls, and microscopy for GPNMB CAR T cell co-culture in TPC-1.** TPC-1 cells were pretreated for 48 h with DMSO vehicle, NVP-BHG712 (2 _._ 5 _𝜇_ M), marimastat (20 _𝜇_ M), or DMH-1 (10 _𝜇_ M) prior to co-culture with untransduced control T cells (UTD, dashed gray curves) or GPNMB CAR T cells (solid dark or drug-colored curves). **(Top left)** Per-drug 0–72 h tumor area trajectories (%, mean _±_ s.d. across Donors 578 and 675) comparing UTD versus GPNMB CAR T cells. **(Bottom left)** Representative 2 _×_ 4 microscopy grid (UTD top row, GPNMB CAR bottom row across all four drug conditions) at 49 _._ 2 h. **(Top right)** Overlaid GPNMB CAR T cell trajectories across all four drug treatments. **(Bottom right)** Endpoint GPNMB CAR tumor area at 49 _._ 2 h (%; bars show two-donor mean _±_ s.d., with individual values for Donor 578 [circles] and Donor 675 [squares]). Despite 2 _._ 08 _×_ surface GPNMB induction by NVP-BHG712, TPC-1 cells remained refractory to GPNMB CAR T cell killing across all conditions (101 _._ 5–104 _._ 0% CAR tumor area). 

92 

