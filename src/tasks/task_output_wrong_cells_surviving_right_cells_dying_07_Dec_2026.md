---
title: "Cell-Fate Routing in Aging: Wrong Cells Surviving vs Right Cells Dying"
description: Task output reframing aging as three routing errors in cell fate (false survival, false death, wrong death mode), with 2024-2026 updates on SCAPs, senolytics trial results, necroptosis and ferroptosis inhibition in mice, age-related efferocytosis decline, and partial reprogramming.
created: 2026-12-07
updated: 2026-12-07
tags: [task-output, aging, cell-death, senescence, apoptosis, necrosis, inflammation, senolytics, inflammaging, efferocytosis]
source: src/notes/cell-death/, src/notes/senescence/, src/notes/hormesis/
---

# Cell-Fate Routing in Aging: Wrong Cells Surviving vs Right Cells Dying

Compiled 07_Dec_2026. Seed framing from the vault conversation of 07_Dec_2026:

> Aging is partly a problem of *the wrong cells surviving* (senescent, pre-malignant) and *the right cells dying* (post-mitotic parenchyma, with lytic inflammation).

This output expands that sentence into a testable routing model, traces it against the vault, and updates it with 2024-2026 literature and trial results.

## Summary

The framing holds as a **necessary but not sufficient** description. Three corrections from the current literature:

1. **There are three errors, not two.** Besides false survival and false death, the dominant age-related harm is often the *mode* of a correct death: a cell that should die silently instead dies lytically (necroptosis, pyroptosis, ferroptosis, parthanatos), releasing [[Damage-Associated Molecular Patterns|DAMPs]]. Mode is a separable axis from identity.
2. **Clearance is a fourth arm.** Even correct, silent apoptosis becomes inflammatory when [[Efferocytosis]] fails, and efferocytosis capacity declines with age (MerTK cleavage, TIM-4 loss, Klf4 and Drp1 decline). Removing a cell and *disposing* of it are different functions.
3. **Each error class carries opposing risks and a different desired direction depending on cell type.** Clearing [[Senescent Cells|senescent cells]] is desirable; clearing pre-malignant [[Oncogene-Induced Senescence|OIS]] cells may raise cancer risk; suppressing necroptosis may impair antiviral defense; enhancing efferocytosis may promote established tumor growth. A single "regulate apoptosis and necrosis" intervention is therefore not well defined.

Among the retrieved 2024-2026 sources, the most direct evidence is for the **false-survival/senescence** and **wrong-mode/necroptosis-ferroptosis** error classes in rodents, with one positive human trial for D+Q in fibrotic MASH and a negative trial for [[Fisetin]]. Partial reprogramming is now clinical-stage (ER-100, Phase 1 safety) and is explicitly aimed at [[Rejuvenation]], though it is not a cell-death intervention.

## Error classes

| Error | Definition | Cell examples | Desired correction | Risk of over-correction |
|---|---|---|---|---|
| **I. False survival** | Damaged, arrested, or dangerous cell persists | [[Senescent Cells]], pre-malignant/OIS, autoreactive lymphocytes, [[Senescent CD8+ T Cells\|senescent CD8 T cells]] | Induce [[Apoptosis]] or immune-mediated killing | Losing tumor suppression, wound-healing cells, developmental senescent cells |
| **II. False death** | Necessary, irreplaceable cell dies | [[Cardiomyocytes]], [[Dopaminergic Neurons]], podocytes, pancreatic β cells, stem/progenitor pools | Promote survival, repair, mitochondrial rescue | Accumulating damaged cells, cancer |
| **III. Wrong mode** | Correct cell dies by a lytic, DAMP-releasing route | [[Necroptosis]], [[Pyroptosis]], [[Ferroptosis]], [[Parthanatos]] in liver, kidney, brain, adipose | Shift to silent apoptosis, or block the lytic executor | Impairing host defense, blocking tumor-suppressive death |
| **IV. Failed clearance** | Correct death, no disposal | Apoptotic cells → [[Secondary Necrosis]]; senescent cells evading NK/CD8 | Restore [[Efferocytosis]] and [[Immune Surveillance\|immune surveillance]] | Enhancing clearance of tumor antigens / tumor-promoting macrophages |

**Testable core prediction:** lifespan/healthspan gain should scale with the *product* of correcting the four error classes, not with any single one. Current mouse data are consistent with additive single-arm effects; they do not yet test the product.

## Vault baseline

- Framing and cell-death taxonomy: [[Apoptosis]], [[Necroptosis]], [[Pyroptosis]], [[Ferroptosis]], [[Parthanatos]], [[Necrosis]], [[Secondary Necrosis]], [[PANoptosis]], [[Regulated Cell Death]]
- Survival-side: [[Senescence]], [[SASP]], [[Senescent Cells]], [[Senescent cell anti-apoptotic pathways|SCAPs]], [[Senolytic Therapy]], [[Senomorphic Therapy]], [[Oncogene-Induced Senescence]], [[Stem Cell Exhaustion]]
- Clearance-side: [[Efferocytosis]], [[Inflammaging]], [[Chronic Inflammation]], [[Senescent CD8+ T Cells]]
- Counterforce: [[Hormesis]], [[Mitohormesis]], [[Autophagy]], [[Mitophagy]]
- Aging frame: [[Aging]], [[Hallmarks of Aging]], [[Healthspan]]
- Prior task outputs: `task_output_cell_death_quadrants_controlled_inflammatory_lens_04_SEP_2026.md`, `task_output_senescence_organ_dysfunction_scenarios_21_Sep_2026.md`, `task_output_sex_dimorphic_cell_death_05_Sep_2026.md`

The vault already states the central asymmetry in two places: [[Apoptosis]] is "removal without inducing inflammation," and [[Senolytic Therapy]] is defined as "disabling anti-apoptotic survival pathways" so that primed senescent cells cross the apoptotic threshold. The two-error framing is therefore a synthesis of existing vault content, not a new mechanism.

## False survival: senescent cells

### Survival machinery

Senescent cells are primed for apoptosis (elevated [[BAX]]/[[BAK]] activity, pro-apoptotic SASP) but held alive by redundant [[Senescent cell anti-apoptotic pathways|SCAPs]]: [[Bcl-2]]/[[Bcl-xL]]/[[Bcl-w]], [[PI3K]]/[[Akt]], [[p53]]/p21 (p21 inhibits [[Caspase-3]]), ephrin/dependence-receptor/[[Src]], HSP90, [[HIF-1α]]. Because the networks are redundant and stimulus-dependent, single-agent [[Senolytics]] have narrow coverage.

### 2024-2026 update

- **SCAP mapping expanded.** Olascoaga et al., *FEBS Journal* 2025 ([doi:10.1111/febs.17402](https://febs.onlinelibrary.wiley.com/doi/10.1111/febs.17402)) identified ~120 SCAP candidate genes from transcriptomic signatures and co-expression networks, nominating AURKA, [[EGFR]], [[IRS1]], [[SMAD4]] and [[KRAS]] as new survival nodes and >600 candidate senolytic molecules by network pharmacology. The key qualifier from that work: SCAP network topology is tissue-specific and rewires with age, which predicts that senolytic sensitivity is not a cell-type-independent property.
- **Immune evasion is a second survival layer.** Senescent fibroblasts express [[HLA-E]], engaging [[NKG2A]] on NK and differentiated [[CD8 T cells]] to inhibit killing ([Nat Commun 2019](https://www.nature.com/articles/s41467-019-10335-5)). A subset of p16-positive senescent cells expresses [[PD-L1]], and [[PD-1]] blockade improves their clearance in mice ([npj Aging 2023](https://www.nature.com/articles/s41514-023-00105-5)). [[Senescent CD8+ T Cells|Senescent CD8 T effector-memory cells]] are themselves functionally impaired and enriched in aging and disease ([Turano et al., bioRxiv 2025](https://www.biorxiv.org/content/10.64898/2025.12.16.694716v1.full.pdf)), so both the cytotoxic effector population and the senescent target population decline with age.

### Human trial status (as of late 2026)

| Agent | Design | Result | Grade |
|---|---|---|---|
| [[Dasatinib]] + [[Quercetin]] | Placebo-controlled, fibrotic MASH, n=31 | Met primary biopsy endpoint: 47% vs 7% [[Fibrosis\|fibrosis]] improvement; more adverse effects on D+Q | Tier 1 (single, small) |
| [[Fisetin]] | Placebo-controlled, [[Osteoarthritis\|knee osteoarthritis]], n=75 | No difference from placebo on the primary outcome was reported | Tier 1 (negative) |
| [[Fisetin]] | AFFIRM (NCT03430037) and AFFIRM-LITE (NCT03675724), frail/older adults | Ongoing since 2018; no results posted; expected 2027 | Pending |
| D+Q / [[Fisetin]] | St. Jude childhood-cancer survivors, n=120 (NCT04733534), walking speed + blood senescence marker | Primary completion expected December 2026 | Pending |
| Foselutoclax (UBX1325, BCL-xL, intravitreal) | Diabetic macular edema, n=52 | Trial trackers report no advantage over the comparator on health outcomes | Tier 1 (negative/ambiguous) |
| [[Navitoclax]] | Hematologic and geriatric pilots | Target engagement; thrombocytopenia limits chronic use | Tier 1 (safety-limited) |

*Note: trial results above are from secondary trial-tracking summaries accessed 07_Dec_2026; the primary publications were not verified in this session and should be checked before citation.*

**Interpretation:** the human evidence supports *target engagement* and one positive disease-specific primary endpoint, not a measured [[Healthspan]] or [[Lifespan]] effect. No human trial has measured lifespan, and none could do so quickly. The animal evidence (fisetin extending median and maximal lifespan in aged mice, Yousefzadeh et al. 2018) remains Tier 3.

### Tumor-suppressive trade-off

OIS is a barrier to neoplastic progression, and OIS cells are senolytic-sensitive. Clearing them may remove that barrier (`src/notes/senescence/Oncogene-Induced Senescence.md`). Any broad senolytic strategy must therefore justify tissue and cell-type selectivity, not only potency.

## False survival: pre-malignant and immune cells

- **Pre-malignant cells** are a population for which death is desirable, but the desirable death is often *immunogenic*, not silent: [[Calreticulin]] exposure, [[ATP]] and [[HMGB1]] release, type I [[Interferon]]. This is the [[Immunogenic Cell Death]] logic behind anthracycline-, oxaliplatin- and radiotherapy-induced anti-tumor immunity, and it sits in tension with the general anti-inflammatory preference in the lytic-inflammation error class.
- **Autoreactive and exhausted immune cells** accumulate with [[Thymic Involution|thymic involution]] and repeated antigen exposure. Senescent CD8 T cells impair clearance of stromal senescent cells, a positive feedback loop between false survival and failed clearance.

## False death: post-mitotic parenchyma

### Mechanism

Post-mitotic cells cannot be replaced by division in proportion to loss, so a single death event is permanent. Neurons under [[DNA Damage|DNA damage]] re-enter the [[Cell Cycle|cell cycle]] from G0, a process estimated in ~11.5% of cortical neurons and ~20% in [[Alzheimer's Disease|Alzheimer's disease]] by DNA-content and [[CYCLIN B1|cyclin B1]] measures ([Life 2021 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7998276/)), and this re-entry sensitizes them to apoptosis. Cardiomyocytes and podocytes are similarly non-renewable at scale.

### Interventional logic

- Suppress the lytic and PARP/AIF arms ([[Parthanatos]]) in acute injury; in rodent ischemia models, female cells preferentially die by caspase-dependent apoptosis and male cells by PARP-1/AIF-dependent necrosis, so modality selection should be sex-stratified (see `task_output_sex_dimorphic_cell_death_05_Sep_2026.md`).
- Restore quality control ([[Mitophagy]]) and [[NAD+]] availability.
- Rejuvenate the epigenome: Life Biosciences' ER-100 (AAV2-OSK, intravitreal) received FDA IND clearance in January 2026, dosed its first patient on 09_Jun_2026 (NCT07290244), and reported first Phase 1 data in October 2026 described as safety with early functional signals ([press summaries](https://grandpasai.com/research/age-reversal/category/01-epigenetic-reprogramming.html)). This is Phase 1 safety data only (Tier 1 for safety; no efficacy data). It is also the principal clinical-stage approach aimed at rejuvenation, and it is not a cell-death intervention: its rationale is restoration of epigenetic information rather than modification of death routing.

### Caveat

Preventing death in damaged post-mitotic cells can convert them into inflammatory or senescent-like states rather than restoring function. The desired endpoint is functional recovery, not survival alone, and survival markers (e.g., [[Annexin V]]−) can be achieved without it.

## Wrong mode: lytic inflammation

### Necroptosis

Mohammed et al., *GeroScience* 2025 (Sathyaseelan/Richardson group) reported that aged `Mlkl−/−` or `Ripk3−/−` mice have lower plasma [[TNFα]] and [[IL-6]], and that short-term [[Necrostatin-1s]] reduced liver necroptosis markers, M1 [[Macrophages|macrophage]] markers, fibrosis and senescence markers in old mice ([Semantic Scholar record](https://www.semanticscholar.org/paper/d229a9659f49f8e3c1126aee6ad95f237c875e05)). The proposed mechanism is a cycle: necroptotic DAMPs induce senescence, and SASP factors induce necroptosis in neighbors. The same paper evaluates lifespan; the lifespan result was not verified from the abstract snippets in this session and should not be assumed positive. Grade: Tier 3.

### Ferroptosis

Fang et al., *Advanced Science* 2025 ([PMC12165029](https://pmc.ncbi.nlm.nih.gov/articles/PMC12165029/)) reported that [[Ferrostatin-1]] and [[Liproxstatin-1]] mitigate chemically and replicatively induced senescence, and that ferrostatin-1 extends lifespan in [[C. elegans]] and improves motor function, tissue integrity and cognition in both prematurely and naturally aged mice, with no adverse effects after six months of treatment. The authors attribute the effect partly to [[GPX4]] upregulation. Among the retrieved sources, this is the most direct 2025 test of ferroptosis inhibition as a healthspan intervention in mammals. Grade: Tier 3 (mammal), Tier 4 (*C. elegans*). Caveats: ferroptosis also has tumor-suppressive and immune-surveillance functions, so the safety of chronic inhibition in cancer-prone tissue remains untested.

### Pyroptosis and parthanatos

Both release [[IL-1β]]/[[IL-18]] and DNA fragments driving [[NLRP3]] and [[cGAS-STING Pathway]]. [[Estrogen|Estradiol]] restrains the NLRP3–pyroptosis axis in females, while [[Gasdermin D]] executor scores can be female-biased in trauma, so priming and execution must be measured separately (`src/notes/cell-death/Pyroptosis.md`).

## Failed clearance

- Aging [[Macrophages|macrophages]] show reduced efferocytosis: MerTK is shed by [[ADAM17]], TIM-4 is downregulated via [[p38 MAPK]], and [[Klf4]] and [[DRP1|Drp1]] activity decline ([Aging Cell 2025, Liu et al.](https://onlinelibrary.wiley.com/doi/full/10.1111/acel.14467); [Mol Cancer 2025](https://link.springer.com/article/10.1186/s12943-025-02484-7); [MedComm 2025](https://onlinelibrary.wiley.com/doi/full/10.1002/mco2.70546)).
- Consequence: apoptotic cells progress to [[Secondary Necrosis]], so the *same* death becomes pro-inflammatory with age. This is the mechanistic reason the pro/anti-inflammatory label is a property of the environment, not only of the pathway.
- Senescent cells upregulate "don't-eat-me" signals such as [[CD47]] and evade NK/CD8 killing, coupling false survival and failed clearance.
- Trade-off: efferocytosis is described as "Janus-faced" in tumor biology, since tumor-associated macrophages can use it to support tumor growth and suppress anti-tumor immunity.

## Hormesis and the cost of blanket suppression

Hormetic interventions ([[Exercise|exercise]], [[Caloric Restriction|caloric restriction]], [[Phytochemicals|phytochemicals]]) appear to act partly through transient low-level ROS, autophagy, and sublethal stress signaling ([[Hormesis]], [[Mitohormesis]], [[Exercise Hormesis]]). Global caspase, necroptosis, or ferroptosis blockade may blunt these adaptive benefits, the same logic as the [[Antioxidant|antioxidant]] paradox in which excess antioxidants suppress mitohormesis. Any routing intervention needs a dose and duty-cycle design, not continuous maximal inhibition. Intermittent senolytic dosing is already the clinical convention for this reason.

## Routing matrix

| Cell population | Error | Desired direction | Candidate lever | Grade |
|---|---|---|---|---|
| Senescent stromal cells | I | ↑ apoptosis | D+Q, fisetin, navitoclax, [[Bcl-xL]] PROTACs | Tier 1 partial (MASH), Tier 3 otherwise |
| Pre-malignant / OIS | I | ↑ immunogenic death | ICD-inducing chemotherapy, oncolytic viruses | Tier 1 in oncology |
| Senescent CD8 T cells | I | ↑ apoptosis | D+Q, PD-1 blockade | Tier 3 |
| Post-mitotic neurons | II | ↓ death | Caspase/PARP inhibitors (sex-matched), mitophagy support, OSK reprogramming | Tier 3; Tier 1 ongoing (ER-100 safety) |
| Cardiomyocytes, podocytes, β cells | II | ↓ death | Necroptosis/ferroptosis inhibition, mitochondrial protection | Tier 3 |
| Hepatocytes (aged liver) | III | ↓ necroptosis | Nec-1s, RIPK3/MLKL inhibition | Tier 3 |
| Aged kidney, brain | III | ↓ ferroptosis | Fer-1, Lip-1, GPX4 support | Tier 3 |
| Apoptotic cells in aged tissue | IV | ↑ efferocytosis | MerTK stabilization, anti-ADAM17, TIM-4 support | Tier 3/4 |
| Tumor cells | I | ↑ death | Ferroptosis induction, ICD | Tier 1 in oncology |

## Conflicts that constrain the model

1. **Tumor suppression vs senolysis.** OIS clearance removes a barrier.
2. **Host defense vs anti-necroptosis.** Necroptosis evolved to kill infected cells; chronic inhibition may raise viral risk.
3. **Anti-inflammation vs immunogenic therapy.** Cancer therapy often wants the opposite polarity from neurodegeneration therapy.
4. **Efferocytosis vs tumor growth.** Enhanced clearance can favor established tumors.
5. **Hormetic benefit vs blunt suppression.**
6. **Sex dimorphism.** Females lean apoptotic, males PARP/AIF-necrotic in the same injury models, so a fixed modality will be unevenly effective.
7. **Timing.** Developmental and wound-healing senescence is beneficial, and continuous early-life clearance has been counterproductive in female mice (Guo et al. 2023, per `src/notes/senescence/Senolytics.md`).

## What changed since the earlier task outputs

- SCAPs are now understood as a larger, tissue-specific, age-rewired network, not a short BCL-2 list.
- Human senolytic data now include one positive placebo-controlled primary endpoint (MASH) and one negative trial (fisetin, knee OA); the earlier task outputs could cite only marker-level evidence.
- Necroptosis and ferroptosis inhibition have moved from association to genetic/pharmacologic causation in mice for inflammation and healthspan.
- Efferocytosis decline is now a mechanistic, receptor-level explanation for the age-dependent shift in immune polarity.
- [[Partial Reprogramming]] has entered Phase 1, so rejuvenation is now a clinical-stage question, though no efficacy data exist.

## Testable predictions

1. Combining a senolytic with a necroptosis inhibitor and an efferocytosis enhancer should produce a larger healthspan effect than the sum of single-arm effects if the arms are multiplicative. Current data support only additive reasoning.
2. Mode-selective interventions ([[MLKL]], [[Gasdermin D|GSDMD]], [[GPX4]]) should reduce inflammaging markers without reducing senescent-cell burden, and senolytics should reduce burden without fully normalizing cytokine levels unless clearance is also restored.
3. If epigenetic information loss is the primary driver, transient OSK should reduce death-routing errors without directly targeting them. If death routing is the primary driver, OSK should fail in tissues with high lytic burden.
4. Tissue-specific SCAP maps should predict senolytic sensitivity better than cell-of-origin. This is directly testable with paired ex vivo senescent cultures.
5. Sex-stratified endpoints should show that caspase-directed therapy benefits females and PARP/necroptosis-directed therapy benefits males in the same disease.

## Open questions

- Does senescent-cell clearance in humans change any hard functional endpoint? The St. Jude and AFFIRM readouts (2026-2027) are the next tests.
- Is the necroptosis-senescence loop causal in humans, or a mouse-liver-specific amplification?
- Does chronic ferroptosis inhibition increase cancer or infection risk in aged mammals? The six-month mouse safety data cover exposure and body weight but do not include a cancer surveillance endpoint.
- Can efferocytosis be enhanced without promoting tumor growth, e.g. tissue-restricted or intermittent?
- Is the "wrong mode" error better treated by blocking executors or by preventing the upstream mitochondrial/lysosomal dysfunction that selects the mode?
- Do hormetic and routing interventions combine or interfere?
- Does the sex-specific modality split hold in humans? No sex-stratified cell-death trial exists.

## Evidence grades

| Claim | Grade | Basis |
|---|---|---|
| Senescent cells resist apoptosis via SCAPs and accumulate with age | Tier 3 | Convergent rodent and human-tissue observations, ex vivo |
| Senolytics extend healthspan in mice | Tier 3 | Multiple rodent studies |
| D+Q improves fibrosis in MASH | Tier 1 | One small placebo-controlled trial (2026) |
| Fisetin clears senescent cells in humans | Tier 1 (negative) | Negative knee OA trial; AFFIRM pending |
| Necroptosis drives aged liver inflammation | Tier 3 | Mohammed et al. 2025 |
| Ferroptosis inhibition extends healthspan | Tier 3/4 | Fang et al. 2025 |
| Efferocytosis declines with age | Tier 3 | Human and mouse macrophage data, reviews 2025 |
| Partial reprogramming is safe in humans | Tier 1 (early) | ER-100 Phase 1; safety framing only |
| Partial reprogramming reverses human aging | Tier 5 | No efficacy data |

## References

- Olascoaga et al. (2025) *FEBS J*. Transcriptomic signatures and network-based methods uncover new SCAPs and senolytics. https://doi.org/10.1111/febs.17402
- Fang et al. (2025) *Adv Sci*. Inhibition of ferroptosis delays aging and extends healthspan across multiple species. https://pmc.ncbi.nlm.nih.gov/articles/PMC12165029/
- Mohammed et al. (2025) *GeroScience*. Impact of Mlkl or Ripk3 deletion on age-associated liver inflammation, metabolic health, and lifespan. https://www.semanticscholar.org/paper/d229a9659f49f8e3c1126aee6ad95f237c875e05
- Liu et al. (2025) *Aging Cell*. Efferocytosis: the Janus-faced gatekeeper of aging and tumor fate. https://doi.org/10.1111/acel.14467
- Efferocytosis in disease therapy (2025) *Mol Cancer*. https://doi.org/10.1186/s12943-025-02484-7
- Efferocytosis in Health and Disease (2025) *MedComm*. https://doi.org/10.1002/mco2.70546
- Pereira et al. (2019) *Nat Commun*. Senescent cells evade immune clearance via HLA-E-mediated NK and CD8+ T cell inhibition. https://doi.org/10.1038/s41467-019-10335-5
- Senescent CD8 T effector memory cells (2025) bioRxiv. https://doi.org/10.64898/2025.12.16.694716
- Post-mitotic brain cell senescence (2021) *Life*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7998276/
- Clinical trial tracking summaries, accessed 07_Dec_2026: https://thelongevityarchive.com/blog/senolytics-2026-evidence ; https://jabbitapp.com/research/senolytics-fisetin-dasatinib-quercetin-longevity-evidence-teardown.html ; https://grandpasai.com/research/age-reversal/category/01-epigenetic-reprogramming.html

## Linking Summary

- New entity note created: [[Immunogenic Cell Death]] (in `cell-death/`).
- New links added: [[Damage-Associated Molecular Patterns]], [[Senescent CD8+ T Cells]], [[Hallmarks of Aging]], [[Healthspan]], [[Lifespan]], [[Aging]], [[HLA-E]], [[NKG2A]], [[PD-L1]], [[PD-1]], [[CD8 T cells]], [[Dasatinib]], [[Quercetin]], [[Fisetin]], [[Osteoarthritis]], [[Navitoclax]], [[Fibrosis]], [[Calreticulin]], [[HMGB1]], [[ATP]], [[Interferon]], [[Thymic Involution]], [[DNA Damage]], [[Cell Cycle]], [[Alzheimer's Disease]], [[CYCLIN B1]], [[Annexin V]], [[NAD+]], [[TNFα]], [[IL-6]], [[Necrostatin-1s]], [[Ferrostatin-1]], [[Liproxstatin-1]], [[C. elegans]], [[GPX4]], [[IL-1β]], [[IL-18]], [[Gasdermin D]], [[Estrogen]], [[ADAM17]], [[p38 MAPK]], [[Klf4]], [[DRP1]], [[CD47]], [[Exercise]], [[Caloric Restriction]], [[Phytochemicals]], [[Antioxidant]], [[Partial Reprogramming]], [[Rejuvenation]]
- Composite candidates normalized to existing parent entities rather than created as new notes: [[Ferroptosis]] (aging section added), [[Efferocytosis]] (aging section added), [[Senescent Cells]] + [[Immune Evasion]] (linked directly; no composite note).
- Canonical-title fixes: `Senescent CD8 T Cells` → [[Senescent CD8+ T Cells]].
- Strong connections to strengthen: [[Senolytic Therapy]] ↔ [[Oncogene-Induced Senescence]] (tumor-suppression trade-off); [[Necroptosis]] ↔ [[SASP]] (bidirectional loop); [[Efferocytosis]] ↔ [[Inflammaging]] (declining clearance as polarity switch); [[Ferroptosis]] ↔ [[Healthspan]]
- Caveat: trial numbers in this output come from secondary trackers; verify against ClinicalTrials.gov and the primary publications before quoting.
