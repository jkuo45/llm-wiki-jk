# Triples vs Wiki Graph Diff

- Triples graph: `/Users/johnnykuo/Projects/llm-wiki-jk/graphify-out/graph.json` (7715 nodes, 40350 edges)
- Wiki graph:    `/Users/johnnykuo/Projects/llm-wiki-jk/wiki-out/graph.json` (3738 nodes, 49319 edges)

## Node overlap

- **Shared** (in both): 3720
- **Wiki-only** (linked, no triple): 18
- **Triples-only** (triple, no wikilink): 3995

## Edge overlap

- Overlap is classified by (source, target) pair, relation-agnostic. Unique pairs: triples 36636 / wiki 49319 — the triples graph carries 40350 links over 36636 pairs (3714 parallel-relation links preserved by the MultiDiGraph rebuild).

- **Wiki-only pairs** (under-extracted triples / curation gaps): 25808
- **Triples-only pairs** (not surfaced as a wikilink): 13125

## Top 20 wiki-only nodes (linked but absent from triples)

| Node | Degree |
| --- | --- |
| CARD | 30 |
| Gene | 29 |
| Methyl Donor | 27 |
| Death Domain | 23 |
| PSC27 | 20 |
| Receptor | 19 |
| Pyrin Domain | 18 |
| Yersinia | 13 |
| Anthraquinonoid | 11 |
| PC3 | 10 |
| Klinefelter Syndrome | 10 |
| HS-1793 | 9 |
| JC-1 | 9 |
| Piperlongumine | 9 |
| SPINK1 | 9 |
| Ruxotemitide | 9 |
| Rucaparib | 6 |
| Echinacea | 0 |

## Top 20 triples-only nodes (triple but no wikilink)

| Node | Degree |
| --- | --- |
| mtDNA | 50 |
| ROS | 48 |
| Ascorbic Acid | 28 |
| MOMP | 28 |
| p21 | 26 |
| CDK4 | 21 |
| DAMP | 13 |
| Efruxifermin | 13 |
| Calcium Ions | 12 |
| CDK6 | 12 |
| Senescence-Associated Secretory Phenotype | 12 |
| Adrenochrome formation | 11 |
| Dandelion Root Extract | 10 |
| Females | 10 |
| Hydroxyl Radical | 9 |
| Metabolic Diseases | 8 |
| PUFA | 8 |
| 14-3-3σ | 8 |
| Carbon monoxide | 8 |
| Mitochondrion | 8 |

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
| ZKSCAN3 | Lysosomal Biogenesis |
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
