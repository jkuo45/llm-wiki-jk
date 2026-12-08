---
title: CellGemma × adrenochrome (MB/AG) protocol runbook
description: Runbook for the CellGemma × adrenochrome (MB/AG) protocol prompts — the one-perturbation-per-prompt constraint, file and command layout, fixed versus assumed parameters, control-cell expression findings that change the readout choice, composition rules, and pre-registered falsifiers.
created: 2026-12-06
updated: 2026-12-08
tags: [task-output, cellgemma, adrenochrome, methylene-blue, aminoguanidine, protocol, runbook, transcriptomics]
---

# CellGemma × adrenochrome (MB/AG) protocol — runbook

Status: prompts built and validated; **no model inference has been run in this
checkout** (32 GB unified memory, no CUDA — an 8B bf16 model at 8k generated
tokens is not practical on CPU). The generated prompts are ready to paste into
the released Hugging Face Space, and `score` consumes the outputs.

## Why the protocol is not one prompt

CellGemma takes exactly one perturbation per prompt: a SMILES string, or a gene
knockdown described by its STRING sentence. It has no drug-combination input —
the additive prior in the report exists only for combinatorial CRISPR — and no
time axis (no pulsing, washout, or sequential state). "The protocol" is
therefore approximated as a set of arms (agent × concentration) on a frozen
control cell, composed afterwards at gene-set level.

## Files

| Path | What |
| --- | --- |
| `scripts/analysis/cellgemma_adrenochrome.py` | prompt builder, response scorer, self-test |
| `src/tasks/cellgemma_adrenochrome/prompts/` | 15 prompts (5 agents × 0.1/1/10 µM) + `manifest.json` |
| `src/tasks/cellgemma_adrenochrome/responses/` | (to be created) model outputs, 10 repeats per arm |

## Commands

```bash
# one-time data (65 MB + 2 × 665 KB)
mkdir -p ~/.cache/cellgemma/decoders/tahoe ~/.cache/cellgemma/decoders/k562
cd ~/.cache/cellgemma
curl -LO https://huggingface.co/google/cellgemma-e4b/resolve/main/controls_sample.json
for d in tahoe k562; do
  curl -L -o decoders/$d/mean_delta_global.json \
    https://huggingface.co/google/cellgemma-e4b/resolve/main/decoders/$d/mean_delta_global.json
done

# build prompts
python3 scripts/analysis/cellgemma_adrenochrome.py emit \
  --out src/tasks/cellgemma_adrenochrome/prompts

# after saving 10 responses per arm as responses/<dataset>/<arm>/r1..r10.txt
python3 scripts/analysis/cellgemma_adrenochrome.py score \
  --repeats-dir src/tasks/cellgemma_adrenochrome/responses/tahoe
```

## What is fixed, and what is an assumption

Fixed by the model: instruction preamble (verbatim), section order, `uM` units,
top-1,000 `Source:` and `Mean Global prediction:` sentences, T = 0.7 sampling.

Assumed by this runbook (recorded in `manifest.json`):

- concentrations 0.1 / 1 / 10 µM are an in-vitro ladder, **not** a PK
  translation of the protocol's oral mg/kg doses;
- one agent per prompt; composition is set-level, not arithmetic;
- a single snapshot per agent — no duration, no washout, no repeat dosing;
- stage-2 decoders are dataset-specific; LFCs are not comparable across them.

## Finding that changes the readout choice

The pre-registered ARE/NRF2 panel is largely **outside the control cell's
top-1,000 genes**, which is the only expression the model sees:

| gene | A549 rank | K562 rank |
| --- | ---: | ---: |
| TXNRD1 | 146 | 929 |
| GCLC | 2,632 | 10,121 (0) |
| SLC7A11 | 2,983 | 4,602 |
| NQO1 | 3,117 | 3,805 |
| HMOX1 | 3,345 | 17,440 (0) |
| GCLM | 4,140 | 1,803 |
| SRXN1 | 19,305 (0) | 6,017 |
| SERPINE1 | 1 | 10,764 (0) |
| CXCL8 | 7,077 | 9,058 (0) |
| CCL2 | 9,381 (0) | 15,370 (0) |

Consequences:

1. **Read stage 1, not stage 2, for these panels.** The rank-ordered `+GENE /
   -GENE` list can name any of the 19,881 genes; the decoder's reconstruction
   depends on baseline expression, and downregulation from a zero baseline is
   structurally impossible (the soft clamp maps it to ≈0).
2. **Choose the cell line for the readout, not for convenience.** NQO1
   induction is the protocol's central claim, and A549/K562 both carry NQO1
   below the sentence cut. A hepatocyte-like line with high baseline NQO1 is a
   better test bed than a convenience line.
3. **A null panel result is uninformative in these cells** — absence of
   predicted induction is indistinguishable from the gene never being visible.

## Composition rule

Per panel gene, count how many arms vote `up` and how many vote `down` after the
Z filter (`score` prints this under `protocol_composition`). Report the vote
count next to each gene; do not sum LFCs across agents. Two arms agreeing is
weak evidence (shared model assumptions), and the report itself notes that
agreement across screens can reflect shared error.

## Falsifiers, fixed before running

- no panel gene survives the Z filter in any arm → no transcriptional
  hypothesis for the protocol at these concentrations;
- NQO1 predicted **down** under adrenochrome or MB → contradicts the vault's
  `NQO1 depends_on Antioxidant Response Element` chain;
- MB and AG arms disagree on the ARE panel → they are not acting on one axis.

## Unverified

Dose, duration, cell-type generality, and any human effect. The protocol's
adrenochrome component is also, in the stable derivatives (carbazochrome, AMM),
drawn by PubChem as the reduced semicarbazone/guanylhydrazone — whether that
structure retains redox-cycling capacity is exactly what the SMILES input
cannot tell the model.
