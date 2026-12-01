# Triples vs Wiki Graph Diff

- Triples graph: `/Users/johnnykuo/Projects/llm-wiki-jk/graphify-out/graph.json` (6842 nodes, 35291 edges)
- Wiki graph:    `/Users/johnnykuo/Projects/llm-wiki-jk/wiki-out/graph.json` (3691 nodes, 48471 edges)

## Node overlap

- **Shared** (in both): 3686
- **Wiki-only** (linked, no triple): 5
- **Triples-only** (triple, no wikilink): 3156

## Edge overlap

- Overlap is classified by (source, target) pair, relation-agnostic. Unique pairs: triples 32830 / wiki 48471 — the triples graph carries 35291 links over 32830 pairs (2461 parallel-relation links preserved by the MultiDiGraph rebuild).

- **Wiki-only pairs** (under-extracted triples / curation gaps): 26345
- **Triples-only pairs** (not surfaced as a wikilink): 10704

## Top 20 wiki-only nodes (linked but absent from triples)

| Node | Degree |
| --- | --- |
| Gene | 29 |
| Methyl Donor | 27 |
| Receptor | 19 |
| SOD3 | 2 |
| Echinacea | 0 |

## Top 20 triples-only nodes (triple but no wikilink)

| Node | Degree |
| --- | --- |
| ROS | 45 |
| mtDNA | 43 |
| MOMP | 28 |
| p21 | 20 |
| Ascorbic Acid | 18 |
| CDK4 | 14 |
| CDK6 | 11 |
| Adrenochrome formation | 11 |
| Females | 10 |
| Dandelion Root Extract | 10 |
| Mitochondrion | 8 |
| Metabolic Diseases | 8 |
| Calcium Ions | 7 |
| PUFA | 7 |
| Whole-Blood NAD | 7 |
| GBF1 | 7 |
| DAPK1 | 6 |
| Physical Activity | 6 |
| ACT001 | 6 |
| TOMM20 | 5 |

## Top 20 wiki-only edges (suggest extracting as triples)

| Source | Target | Link count |
| --- | --- | --- |
| Zscan4 | PRDX6 | 1.0 |
| Zscan4 | HSC70 | 1.0 |
| Zscan4 | Apigenin | 1.0 |
| Zone 2 Cardio | Metabolic Flexibility | 1.0 |
| Zingiber officinale | TRAIL | 1.0 |
| Zingiber officinale | STAT3 | 1.0 |
| Zingiber officinale | PI3K-Akt Signaling | 1.0 |
| Zingiber officinale | p53 | 1.0 |
| Zingiber officinale | NF-κB | 1.0 |
| Zingiber officinale | Mitochondrial ROS | 1.0 |
| Zingiber officinale | DR5 | 1.0 |
| Zingiber officinale | Caspase-8-c-FLIP Rheostat | 1.0 |
| Zingiber officinale | Caspase-8 | 1.0 |
| Zingiber officinale | Apoptosis | 1.0 |
| Zinc Finger | Mitochondrial Targeting Sequence | 1.0 |
| Zinc Finger | Mitochondrial Matrix | 1.0 |
| Zinc Finger | FokI | 1.0 |
| Zinc | Transferrin | 1.0 |
| Zinc | Oxidative Stress | 1.0 |
| Zinc | Mitochondrial Dysfunction | 1.0 |

## Top 20 triples-only edges (not reflected in any wikilink)

| Source | Target |
| --- | --- |
| zVAD | Caspases |
| Zone 2 Cardio | Mitochondrial Biogenesis |
| Zona Reticularis | Adrenal Androgens |
| Zona Glomerulosa | Aldosterone |
| Zona Fasciculata | Cortisol |
| ZKSCAN3 | Lysosomal and autophagy genes |
| Zinc Supplementation | Amyloid-Beta in ApoE ε4 Carriers |
| Zinc Supplementation | Alzheimer's Disease |
| Zinc Finger | DNA |
| Zinc | SOD1 |
| Zinc | NMDA receptor |
| Zinc | Metallothionein |
| Zinc | Eryptosis |
| Zinc | Copper Deficiency |
| Zinc | Albumin |
| Zidovudine | Eryptosis |
| Zellweger syndrome | Plasmalogen |
| Zellweger syndrome | PEX gene mutations |
| Zellweger syndrome | PEX |
| Zellweger syndrome | Peroxisome |
