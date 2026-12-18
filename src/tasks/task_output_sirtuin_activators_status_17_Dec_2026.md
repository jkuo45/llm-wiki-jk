---
title: Status of sirtuin activators named in Alcaín and Villalba 2009
description: Web-research status report (accessed 2026-12-17) on resveratrol, SRT501, piceatannol, butein, isoliquiritigenin, fisetin, quercetin, quinoxalines, SRT1460, SRT1720, SRT2183, SRT2104, and successor compounds, covering preclinical status, human trials, trial registry records, and mechanism updates.
created: 2026-12-17
updated: 2026-12-17
source: ClinicalTrials.gov API v2; PubMed/PMC; company and trade press
author:
  - opencode research agent
tags:
  - task-output
  - sirtuins
  - sirtuin-activators
  - stac
  - resveratrol
  - srt1720
  - srt2104
  - clinical-trials
---

# Status of sirtuin activators named in Alcaín and Villalba 2009

**Research date:** 2026-12-17. **Method:** ClinicalTrials.gov API v2 queries (`sirtuin`, `SIRT1 activator`, `SRT2104`, `resveratrol`, `fisetin`, `SIRT6`, `SIRT3`, `NAD+ precursor`, `piceatannol`) plus PubMed/PMC and trade-press searches. Registry status is as returned on the query date; sponsor-reported trial records are not independent efficacy evidence.

> [!important] Bottom line
> No synthetic SIRT1 activator is in clinical development as of 2026-12-17. SRT2104 was the only synthetic STAC to reach Phase II; its 14 registered trials (2009–2012) are all completed or withdrawn, and GSK closed Sirtris in 2013. SRT501 (resveratrol formulation) was terminated in 2010 after cast nephropathy in a multiple-myeloma trial. SRT1720, SRT1460, SRT2183 and the S BIO quinoxalines were never tested in humans. The compounds still in human trials are resveratrol (supplement-grade and one new Phase 2a in Parkinson's disease, NCT07592767), fisetin and quercetin (developed as senolytics, not as SIRT1 activators), piceatannol (small supplement RCT), and NAD⁺ precursors (indirect sirtuin-NAD pathway, not STACs).

## Status at a glance

| Compound (2009 review claim) | Highest evidence then | Current status (Dec 2026) | Highest human evidence now |
| --- | --- | --- | --- |
| Resveratrol | SIRT1 activation in vitro; rodent metabolic/neuro data | ~200 registered human studies across ≥24 indications; supplement and food ingredient; no approved indication | Phase 2 AD (NCT01504854) biomarker signal only; 2025 meta-analysis of 11 RCTs null for SIRT1 gene/protein/serum |
| SRT501 | Phase Ib T2D, Phase IIa ongoing | Development halted 2010 (myeloma cast nephropathy, 5/24 patients); not developed further | Phase Ib/IIa only; terminated |
| Piceatannol | In vitro STAC | Small supplement RCTs (passion-fruit seed extract) | 2024 randomized trial, SIRT1 mRNA increased in whole blood |
| Butein | In vitro STAC | No animal or human development | None |
| Isoliquiritigenin | In vitro STAC | No clinical development | None |
| Fisetin | In vitro STAC; *Drosophila* lifespan +23% | Repositioned as senolytic; multiple Phase 2 trials 2019–2026 | Knee OA Phase I/II in 74 patients negative (2025); carpal tunnel single-arm improved BCTQ; AFFIRM/AFFIRM-LITE no posted results |
| Quercetin | In vitro STAC | Developed as senolytic in dasatinib+quercetin (D+Q) | D+Q Phase 2 osteoporosis: primary endpoint (CTx) null; P1NP increased |
| Quinoxalines (S BIO) | 147,000-compound screen, >2-fold SIRT1 activation | No follow-up publication or trial found | None |
| SRT1460 | Preclinical | Preclinical only | None |
| SRT1720 | Preclinical, EC₁.₅ 0.16 μM | Preclinical only; still used as a tool compound | None |
| SRT2183 | Preclinical | Preclinical only | None |
| SRT2104 | (not in review; first human trial 2009) | 14 registered trials, all completed/withdrawn; GSK discontinued; Sirtris closed 2013 | Phase II psoriasis (n=91 across dose groups): 35% good-to-excellent histological improvement vs 5% historical control; Phase II T2D null for glucose/insulin; PK highly variable |

## The Sirtris program, 2008–2013

GSK acquired Sirtris for US$720 million in 2008. SRT501 (micronized resveratrol) was terminated in 2010 after a Phase IIa multiple-myeloma trial (NCT00920556) recorded cast nephropathy in 5 of 24 patients on SRT501 alone; GSK attributed the renal failure to underlying disease exacerbated by dehydration from nausea, vomiting and diarrhoea, judged the formulation to "may only offer minimal efficacy", and halted all development. GSK closed the Sirtris Cambridge site in 2013 and folded the remaining STACs into internal R&D. SRT2379 (Phase I, no effect on LPS-induced cytokine response at up to 1,000 mg) and SRT3025 (Phase I, dose-dependent QTc prolongation) were both stopped after early human studies.

Vendors still list SRT2104 as "currently in Phase 2" (e.g., Selleck, MedKoo); ClinicalTrials.gov shows no active or recruiting SRT2104 study and no sponsor-sponsored trial start after 2012. The 2025 preclinical DMD paper (Cell Death & Disease) and 2026 sepsis acute-kidney-injury rat study (Renal Failure, n=4 per group) are academic reuse of the compound, not development.

## Mechanism corrections since 2009

The review flagged the fluorophore-conjugated-substrate caveat (§2.1) as unresolved. Subsequent work:

- **Direct allosteric activation is substrate-selective.** STACs lower the peptide *K*ₘ only for substrates carrying hydrophobic residues (or a fluorophore) at the position interacting with the N-terminal STAC pocket; Glu230 in SIRT1 is required (Hubbard et al., *Science* 2013). The earlier claim that activation was purely an assay artifact (Pacholec et al., *JBC* 2010; Pfizer) was partly reversed for SRT1720/SRT1460-class compounds but the fluorophore-tag dependence remains a valid concern for native substrates.
- **Resveratrol activates SIRT1 indirectly in vivo via PDE4.** Park et al. (*Cell* 2012) reported that resveratrol inhibits cAMP phosphodiesterases, raising cAMP→Epac1→CaMKII→AMPK, which increases NAD⁺ and activates SIRT1 downstream. Butein, fisetin and quercetin are also PDE inhibitors; SRT1720, SRT2183 and SRT1460 are stronger PDE inhibitors than resveratrol in that analysis (Chung, *Aging* 2012).
- **SRT1720 is also a SIRT3 inhibitor.** Jin et al. 2009 and Nguyen et al. 2013 (structure with SIRT3-NAD⁺-analog) place SRT1720 in the SIRT3 acetyl-lysine channel. The compound is not SIRT1-selective.
- **Mouse lifespan data.** SRT1720 extended mean lifespan 8.8% in standard-diet mice (Mitchell et al., *Cell Reports* 2014) and 18–21.7% in obese diabetic mice (NIA study), with no effect on maximum lifespan; these are rodent results, not human-applicable.

## What is registered as active (ClinicalTrials.gov, 2026-12-17)

| NCT | Compound / target | Phase | Status | Lead sponsor | Notes |
| --- | --- | --- | --- | --- | --- |
| NCT07592767 | trans-resveratrol (JOTROL) / SIRT1 | Phase 2a | Recruiting (start 2026-09-17, end 2029-06-01) | Georgetown University | Parkinson's disease, n=30, 2 doses vs placebo; the only new Phase 2 of any STAC |
| NCT07245979 | "sirtuin activators" supplement | NA | Recruiting (2025-10-08 to 2027-03-01) | Poznan University of Life Sciences | Overweight/obesity, women 40–65, n=120; supplement not a defined drug |
| NCT07500649 | fucoidan (described as SIRT6 activator) | NA | Recruiting (2025-07-01 to 2027-12-31) | National University of Singapore | Pre-frail men, n=60, primary endpoint GrimAge; fucoidan is a dietary polysaccharide, not MDL-800-class SIRT6 activator |
| NCT07471048 | Magnolia officinalis extract (marketed as SIRT3 activator) | NA | Recruiting (2026-03-01 to 2029-09-01) | Sirt3 LLC | Consumer supplement, psoriasis, n=100 |
| NCT05595499, NCT06113016 | Fisetin | Phase 2 | Recruiting | UCLA | Breast-cancer survivors, physical function/frailty |
| NCT06399809, NCT06133634, NCT07871162 | Fisetin | Phase 2 | Recruiting | Northwestern / Colorado | Peripheral artery disease, vascular function |
| NCT07279714 | Fisetin | Phase 2 | Completed | Sunnybrook | Mild Alzheimer's disease |
| NCT04313634 | Dasatinib + quercetin | Phase 2 | Completed | Mayo Clinic | Osteoporosis; CTx primary endpoint null |
| NCT05040321 | MIB-626 (NMN) / sirtuin-NAD | Phase 1/2 | Completed 2026-04-30 | Brigham and Women's | Alzheimer's disease, n=22, CSF target engagement; results not yet posted |
| NCT06815991 | MIB-725 (NMN-class) | Phase 1a | Recruiting | Metro International Biotech | Healthy adults |
| — | NR (nicotinamide riboside) | Phase 2/3 | Multiple active | ChromaDex / academic | NAD⁺ precursor; indirect, not a STAC |

No recruiting or active trial of a synthetic SIRT1, SIRT3, SIRT5 or SIRT6 small-molecule activator was found. MDL-800, UBCS039 (SIRT6), honokiol (SIRT3), SIRT5-activator compound 30, SCIC2/SCIC2.1 and recent virtual-screening hits remain preclinical.

## Compound-by-compound detail

### Resveratrol and SRT501

- 2024 systematic review of purified resveratrol trials: almost 200 studies, ≥24 indications, no conclusive efficacy in any indication, generally tolerated up to 1 g/day.
- 2025 GRADE-assessed meta-analysis of 11 RCTs: no significant effect on SIRT1 gene expression (SMD 0.05, 95% CI −0.24 to 0.34), protein (SMD 0.3, 95% CI −0.15 to 0.77) or serum SIRT1 (MD −0.04, 95% CI −0.24 to 0.16); subgroup signal in blood tissue and trials <12 weeks (low certainty).
- Alzheimer's Phase 2 (Turner et al., *Neurology* 2015, n=120; NCT01504854): CSF and plasma Aβ40 stabilised vs placebo decline, but brain volume loss was greater on resveratrol and the trial was not powered for clinical outcomes. No Phase 3 followed.
- A 2025 randomized trial in knee osteoarthritis (n=123, 500 mg/day, 16 weeks) reported reduced frailty and pain scores with higher plasma SIRT1; single trial, surrogate endpoints.
- SRT501: see above. Longevinex and Resvida remain consumer supplement brands; no drug development.

### Piceatannol, butein, isoliquiritigenin

- Piceatannol: a 2024 randomized, double-blind, placebo-controlled trial of passion-fruit seed extract reported higher whole-blood SIRT1 mRNA and mitochondrial-biogenesis gene expression; endpoints are expression-level, n small, supplement product. No drug development.
- Butein and isoliquiritigenin: 2006–2026 literature is in vitro/rodent only; neither has a registered human trial or a development program. Both are recognised PDE inhibitors, which confounds SIRT1 attribution.

### Fisetin and quercetin (senolytic pivot)

- Fisetin was a weak STAC in the 2003–2004 screens and is now developed exclusively as a senolytic.
- Knee osteoarthritis Phase I/II (n=74, 20 mg/kg × 2 days × 3 cycles): no difference in MRI T2, pain, function, gait or strength vs placebo; no safety signal (2025 OARSI abstract).
- Carpal tunnel Phase 2 single-arm (n=40, NCT05416515): Boston Carpal Tunnel score −0.5 ± 0.6 at 60 days; no control arm.
- AFFIRM (NCT03430037) and AFFIRM-LITE (NCT03675724): Mayo Clinic, n=40 each, status "enrolling by invitation", no posted results as of 2026-10.
- Pilot biological-age study (2024, n=10, 500 mg/day 1 week/month × 6 months): biological age fell in 4/10, rose in 5/10; no telomere change.
- Quercetin is used in the D+Q senolytic combination. Phase 2 bone trial in postmenopausal women (n=60): CTx primary endpoint null; P1NP +16% at 2 and 4 weeks. Quercetin inhibited SIRT1 in some enzyme assays (Kahyo et al.) and is a PDE inhibitor; SIRT1-activation attribution in humans is not established.

### Quinoxalines (S BIO PTE LTD)

The 2006 screen (Nayagam et al.) reported >2-fold SIRT1 activation, lipolysis at 5–50 μM and TNF-α suppression at 20–60 μM. No animal data, no follow-up publication and no ClinicalTrials.gov record were found. Program appears dormant.

### SRT1460, SRT1720, SRT2183

Preclinical only. SRT1720 is the most cited tool compound (EC₁.₅ 0.16 μM; oral bioavailability 50% in mice). It has no human safety, PK or efficacy data and is not under regulatory development. Off-target activity at SIRT3 and at PDEs limits target attribution. Separately, a Sept 2026 rat CLP-sepsis study reported lower creatinine/BUN and preserved mitochondrial ultrastructure with SRT1720 and opposite changes with the SIRT1 inhibitor EX-527; the groups were n=4, 24 h endpoint, male rats.

### SRT2104 (the one that reached Phase II)

- 14 registered studies (2009–2012): Phase I healthy volunteers, elderly volunteers, endotoxin challenge, food effect, bioavailability; Phase II T2D (NCT00937326, NCT01018017), psoriasis (NCT01154101), ulcerative colitis (NCT01453491); one Phase I withdrawn (NCT01039909).
- Phase I elderly (n=24, 28 days, up to 2,000 mg): well tolerated; decreased total cholesterol, LDL and triglycerides; no effect on oral glucose tolerance.
- Phase II T2D (Baksi et al., *Br J Clin Pharmacol* 2014, 4 doses): no dose-related change in glucose or insulin; PK not dose-proportional with large between-subject variability; lipid improvements.
- Phase II psoriasis (Krueger et al., *PLoS One* 2015, 12 weeks, 250–1000 mg): 35% good-to-excellent histological improvement vs 5% historical placebo rate; histology not concordant with PASI; skin drug levels predicted response.
- Phase Ib ulcerative colitis (Sands et al. 2016): modest, non-significant efficacy; no placebo arm; faecal calprotectin fell ~75%.
- Cardiometabolic crossover study (Noh et al., *Open Heart* 2017, n=15): predominantly neutral endothelial/fibrinolytic effects; weight −0.93 kg but HbA1c rose 0.48%.
- No active trial, no marketing application.

### Sirtuin inhibitors as the clinical counter-example

Selisistat (EX-527, SIRT1 inhibitor) reached Phase II in Huntington's disease (n=144, 12 weeks, 50/200 mg): safe apart from liver-enzyme increases in a subset, no effect on clinical assessments; development stopped. No sirtuin-directed small molecule has been approved for any indication, activator or inhibitor.

## What is currently in clinical use or trials instead

- **Resveratrol** remains a supplement and food ingredient, with one new Phase 2a in Parkinson's disease (NCT07592767, 2026–2029) and many investigator-initiated small trials.
- **Fisetin and quercetin** are the only polyphenols from the 2009 review whose human programs are expanding, and only as senolytics.
- **NAD⁺ precursors (NR, NMN)** supply the same pathway indirectly. FDA reversed its 2022 exclusion and confirmed NMN lawful as a dietary supplement on 2025-09-29; Metro International Biotech continues pharmaceutical NMN (MIB-626 completed Phase 1/2 in AD, MIB-725 in Phase 1a).
- **SIRT6 activators** (MDL-800, UBCS039, Galilei Biosciences RM series) and SIRT3 activators remain preclinical; the only registered "SIRT6 activator" trial uses fucoidan, a dietary polysaccharide.
- **Sirtuin expression-based approaches** and gene therapy claims appear in commercial material without registered trials.

## Discrepancies between the 2009 review and current records

- The review states human trials of a synthetic SIRT1 activator had begun and a 100 mg/day oral dose was planned; the compound was SRT2104, it reached Phase II at 250–2,000 mg/day, and it was discontinued.
- Vendor pages continue to list SRT2104 as "Phase 2" and SRT1720 as an "SIRT1 activator"; registry and publication records show no active development for either.
- The 2009 claim that resveratrol is the most potent natural STAC is superseded by the substrate-selectivity and PDE-inhibition findings; the review's own caveat about fluorophore-conjugated substrates was the correct warning.
- The review's patent landscape and Longevinex/Resvida descriptions reflect 2008 status; none became approved therapeutics.

## Open questions

- Whether the allosteric STAC site can yield a compound with reliable oral exposure and selectivity sufficient for a modern Phase II remains untested; SRT2104 PK variability was the stated limitation.
- Whether SIRT6 activation by fucoidan is direct or indirect is unestablished; the NUS trial measures epigenetic age, not target engagement.
- Whether the 2025 resveratrol osteoarthritis and piceatannol mRNA findings replicate in powered trials is unknown.

## Sources

- ClinicalTrials.gov API v2, accessed 2026-12-17 (NCT records cited above).
- Alcaín FJ, Villalba JM. *Expert Opin Ther Pat* 2009;19(4):403–414. doi:10.1517/13543770902762893.
- Baksi A et al. *Br J Clin Pharmacol* 2014;78(1):69–77. PMID 24446723.
- Krueger JG et al. *PLoS One* 2015;10(12):e0142081.
- Noh RM et al. *Open Heart* 2017;4:e000647. PMID 28912956.
- Jacobson EW et al. *Br J Clin Pharmacol* 2014 (SRT2104 T2D).
- Libri V et al. *PLoS One* 2012;7(12):e51395.
- Turner RS et al. *Neurology* 2015;85(16):1383–1391.
- Park SJ et al. *Cell* 2012;148(3):421–433.
- Hubbard BP et al. *Science* 2013;339(6124):1216–1219.
- Pacholec M et al. *J Biol Chem* 2010;285:8340–8351.
- Chung JH. *Aging* 2012;4(3):144–145.
- Dai H, Sinclair DA, Ellis JL, Steegborn C. *Pharmacol Ther* 2018;188:140–154. PMID 29577959.
- Mitchell SJ et al. *Cell Rep* 2014;6(5):1–10 (SRT1720 lifespan).
- GSK/Sirtris termination: FierceBiotech 2010-12-01; Myeloma Beacon 2010-11-30; Nature blog 2010.
- Sirtris closure: FierceBiotech 2013-04.
- Resveratrol systematic review 2024: *Nutrients* 2024;16(1):123 (PMC10815776).
- Resveratrol SIRT1 meta-analysis 2025: *J Acad Nutr Diet* 2025. doi:10.1016/j.jand.2025.03.011.
- Resveratrol knee OA RCT 2025: *Int J Food Sci Nutr* 2025. doi:10.1080/09637486.2025.2563670.
- Piceatannol RCT 2024: *Life* 2024;14(5):589.
- Fisetin knee OA Phase I/II 2025: *Osteoarthritis Cartilage* 2025;33:S456.
- D+Q bone Phase 2: *Nat Med* 2024 (PMC11705617).
- Fisetin biological-age pilot 2024: PMID 39269340.
- Selisistat Phase II HD: *J Neurol Neurosurg Psychiatry* 2014;85:A102.
- SRT1720 sepsis AKI 2026: *Renal Failure* 2026. doi:10.1080/0886022X.2026.2723540.
- SRT2104 DMD 2025: *Cell Death Dis* 2025. doi:10.1038/s41419-025-07595-z.
- FDA NMN reversal: FDA letters 2025-09-29, reported by Natural Products Association.
