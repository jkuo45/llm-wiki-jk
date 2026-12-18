#!/usr/bin/env python3
"""Run the adrenochrome (MB/AG) protocol through CellGemma, one agent at a time.

CellGemma takes exactly one perturbation per prompt. "The protocol" is therefore
not an input: it is a set of arms (one per agent x concentration) that this
script builds, and then composes at the gene-set level.

Two modes, both offline except for the one-time data download:

  emit   build prompt files exactly as the released model expects, with a
         frozen control cell, the shipped mean-shift prior, and a manifest
         (sha256 per prompt + the assumptions this script cannot derive).
  score  read the model's `+GENE/-GENE` outputs back in, apply the report's
         replicate-consistency Z filter, and score the pre-registered readout
         panels against a hypergeometric null.

Data (not vendored; download once):

  mkdir -p ~/.cache/cellgemma
  cd ~/.cache/cellgemma
  curl -LO https://huggingface.co/google/cellgemma-e4b/resolve/main/controls_sample.json
  for d in tahoe k562; do
    mkdir -p decoders/$d
    curl -L -o decoders/$d/mean_delta_global.json \
      https://huggingface.co/google/cellgemma-e4b/resolve/main/decoders/$d/mean_delta_global.json
  done

Run:

  python3 scripts/analysis/cellgemma_adrenochrome.py emit  --data-dir ~/.cache/cellgemma --out src/tasks/cellgemma_adrenochrome/prompts
  python3 scripts/analysis/cellgemma_adrenochrome.py score --repeats-dir src/tasks/cellgemma_adrenochrome/responses/tahoe
  python3 scripts/analysis/cellgemma_adrenochrome.py --self-test

Response layout for `score` (one file per repeat, any names ending .txt):

  responses/tahoe/methylene_blue_0.1uM/r1.txt … r10.txt
  responses/tahoe/adrenochrome_5uM/r1.txt …

Nothing here is a dosing recommendation. Concentrations are an explicit
in-vitro assumption: the protocol's oral mg/kg doses are not converted to
micromolar by this script, because that conversion needs a PK model the vault
does not contain. Change LADDER and say so in the manifest.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import statistics
import sys
from pathlib import Path

G = 19_881  # CellGemma gene vocabulary size
EPS = 1e-3

# Verbatim from https://gemma.ai/models/cellgemma/inference/ . The preamble,
# section order and turn tokens are load-bearing; do not reword.
INSTRUCTION = (
    "Examine how the single-cell sample, captured in 'Source:', responds"
    " transcriptionally to the perturbation under the stated experimental"
    " conditions. You are given the dataset-wide average prediction in 'Mean"
    " Global prediction:' and you need to predict the residual from that mean"
    " to the true final expression."
)

# Protocol agents with a defined structure. SMILES are PubChem canonical
# (retrieved 2026-12-05); CID is kept so the string can be re-verified.
AGENTS = {
    "methylene_blue": {
        "label": "Methylene blue",
        "smiles": "CN(C)C1=CC2=C(C=C1)N=C3C=CC(=[N+](C)C)C=C3S2.[Cl-]",
        "cid": 6099,
    },
    "aminoguanidine": {
        "label": "Aminoguanidine",
        "smiles": "C(=NN)(N)N",
        "cid": 2146,
    },
    "adrenochrome": {
        "label": "Adrenochrome",
        "smiles": "CN1CC(C2=CC(=O)C(=O)C=C21)O",
        "cid": 5898,
    },
    "carbazochrome": {
        "label": "Carbazochrome",
        "smiles": "CN1CC(C2=CC(=C(C=C21)O)N=NC(=O)N)O",
        "cid": 2557,
    },
    "adrenochrome_monoaminoguanidine": {
        "label": "Adrenochrome monoaminoguanidine",
        "smiles": "CN1CC(C2=CC(=C(C=C21)O)N=NC(=N)N)O",
        "cid": 2034,
    },
}

# ponytail: a fixed ladder, not a PK translation. One rung per decade brackets
# the plausible in-vitro range; widen it if a Cmax estimate is available.
LADDER = (0.1, 1.0, 10.0)

# Pre-registered readout panels, from vault triples. Adding genes after seeing
# output voids the test; edit here before running.
PANELS = {
    "ARE_NRF2": [
        "NQO1", "HMOX1", "GCLM", "GCLC", "TXNRD1", "SRXN1", "SLC7A11",
    ],
    "SASP": ["IL6", "CXCL8", "IL1B", "MMP3", "CCL2", "SERPINE1"],
}

TOKEN = re.compile(r"([+-])([A-Za-z0-9._-]+)")


# ---------------------------------------------------------------- prompt build

def drug_text(agent: str, um: float) -> str:
    a = AGENTS[agent]
    return (
        f"Drug name: {a['label']}\n"
        f"Drug SMILES: {a['smiles']}\n"
        f"Concentration: {um:g} uM"
    )


def build_prompt(perturbation_text: str, source: str, mean: str) -> str:
    return (
        f"{INSTRUCTION}\n\n"
        f"{perturbation_text}\n\n"
        f"Source: {source}\n\n"
        f"Mean Global prediction: {mean}\n"
        "Target: "
    )


def top_sentence(expr: list[float], genes: list[str], k: int = 1000) -> str:
    order = sorted(range(len(expr)), key=lambda i: -expr[i])
    picked = [i for i in order if expr[i] > 0][:k]
    return " ".join(genes[i] for i in picked)


def load_control(data_dir: Path, dataset: str, idx: int):
    controls = json.loads((data_dir / "controls_sample.json").read_text())
    block = controls[dataset]
    genes = [g.upper() for g in block["genes"]]
    ctrl = [float(x) for x in block["cells"][idx]["expression"]]
    dels = {
        k.upper(): float(v)
        for k, v in json.loads(
            (data_dir / "decoders" / dataset / "mean_delta_global.json").read_text()
        ).items()
    }
    baseline = [max(0.0, x + dels.get(g, 0.0)) for g, x in zip(genes, ctrl)]
    return {
        "cell_line": block.get("cell_line"),
        "cell_line_id": block.get("cell_line_id"),
        "cell_id": block["cells"][idx].get("cell_id"),
        "genes": genes,
        "source": top_sentence(ctrl, genes),
        "mean": top_sentence(baseline, genes),
    }


def cmd_emit(a) -> int:
    data = Path(a.data_dir).expanduser()
    if not (data / "controls_sample.json").exists():
        sys.exit(f"missing {data/'controls_sample.json'} — see module docstring")
    ctrl = load_control(data, a.dataset, a.cell)
    out = Path(a.out)
    tpl = hashlib.sha256(build_prompt("X", "S", "M").encode()).hexdigest()[:16]
    manifest = {
        "dataset": a.dataset,
        "decoder": a.dataset,
        "control": {k: ctrl[k] for k in ("cell_line", "cell_line_id", "cell_id")},
        "template_sha256_16": tpl,
        "instruction_verbatim": True,
        "concentration_ladder_uM": list(LADDER),
        "assumptions": [
            "concentrations are an in-vitro ladder, not a PK translation of the protocol's oral doses",
            "one agent per prompt; the protocol is composed at gene-set level, not in one prompt",
            "no time axis: a single snapshot per agent, no pulsing, washout or sequencing",
            "stage-2 decoders are dataset-specific; LFCs across datasets are not comparable",
        ],
        "readout_panels": PANELS,
        "prompts": [],
    }
    for agent in AGENTS:
        for um in LADDER:
            name = f"{agent}_{um:g}uM"
            text = build_prompt(drug_text(agent, um), ctrl["source"], ctrl["mean"])
            p = out / f"{a.dataset}__{name}.txt"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
            manifest["prompts"].append(
                {
                    "arm": name,
                    "agent": agent,
                    "um": um,
                    "file": p.name,
                    "bytes": len(text.encode()),
                    "sha256_16": hashlib.sha256(text.encode()).hexdigest()[:16],
                }
            )
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"wrote {len(manifest['prompts'])} prompts to {out}")
    print(f"template {tpl} · control {ctrl['cell_line']} ({ctrl['cell_id']})")
    print(f"source tokens {len(ctrl['source'].split())} · mean tokens {len(ctrl['mean'].split())}")
    # readout feasibility: a panel gene that is absent from the control cell
    # cannot be reconstructed, whatever the model predicts.
    src = set(ctrl["source"].split())
    for panel, genes in PANELS.items():
        missing = [g for g in genes if g not in src]
        print(f"panel {panel}: {len(genes)-len(missing)}/{len(genes)} present in control top-1000"
              + (f" · absent {missing}" if missing else ""))
    return 0


# --------------------------------------------------------------------- scoring

def parse_response(text: str) -> dict[str, float]:
    """+GENE/-GENE list -> signed rank weight in [-1, 1].

    Stage 1 emits ranks, not LFCs. The weight is (N - rank)/N, which preserves
    the model's own ordering; it is a rank proxy, not an effect size.
    """
    hits = TOKEN.findall(text)
    n = len(hits) or 1
    out: dict[str, float] = {}
    for rank, (sign, gene) in enumerate(hits):
        w = (n - rank) / n
        out[gene.upper()] = w if sign == "+" else -w
    return out


def consensus(repeats: list[dict[str, float]]) -> dict[str, float]:
    """Report eq. M.15 over genes: t = mu / max(sigma/sqrt(M), eps), Z = (t - mean t)/sd t.

    mu is the signed rank weight, so a gene that flips direction between
    repeats has mu near 0 and does not survive. Returns {"GENE": Z} for
    up-regulated and {"-GENE": Z} for down-regulated.
    """
    genes = set().union(*repeats) if repeats else set()
    m = len(repeats)
    stats = {}
    for g in genes:
        vals = [r.get(g, 0.0) for r in repeats]
        mu = statistics.fmean(vals)
        sd = statistics.pstdev(vals) if m > 1 else 0.0
        stats[g] = (mu, mu / max(sd / math.sqrt(m), EPS))
    ts = [t for _, t in stats.values()]
    if len(ts) < 2:
        return {}
    mt, st = statistics.fmean(ts), statistics.pstdev(ts) or 1.0
    out = {}
    for g, (mu, t) in stats.items():
        z = (t - mt) / st
        if mu > 0 and z > 0:
            out[g] = z
        elif mu < 0 and z < 0:
            out["-" + g] = -z  # direction is in the key; keep Z positive
    return out


def panel_hits(up: set[str], down: set[str], genes: list[str]):
    return {
        "up": sorted(set(genes) & up),
        "down": sorted(set(genes) & down),
    }


def hypergeom_tail(k: int, n: int, K: int, N: int = G) -> float:
    """P(X >= k) for X ~ Hypergeometric(N, K, n)."""
    if k <= 0:
        return 1.0
    lo = max(k, 0)
    hi = min(K, n)
    denom = math.comb(N, n)
    return sum(math.comb(K, x) * math.comb(N - K, n - x) for x in range(lo, hi + 1)) / denom


def cmd_score(a) -> int:
    root = Path(a.repeats_dir)
    arms = sorted(p for p in root.iterdir() if p.is_dir()) if root.is_dir() else []
    if not arms:
        sys.exit(f"no arm directories under {root}")
    report = {"arms": {}, "panels": PANELS}
    for arm in arms:
        files = sorted(arm.glob("*.txt"))
        if not files:
            continue
        reps = [parse_response(f.read_text()) for f in files]
        cons = consensus(reps)
        up = {g for g in cons if not g.startswith("-")}
        down = {g[len("-"):] for g in cons if g.startswith("-")}
        row = {
            "repeats": len(files),
            "consensus_up": len(up),
            "consensus_down": len(down),
            "panels": {},
        }
        total = len(up) + len(down)
        for name, genes in PANELS.items():
            h = panel_hits(up, down, genes)
            k = len(h["up"]) + len(h["down"])
            row["panels"][name] = {
                **h,
                "observed": k,
                "expected_random": round(len(genes) * total / G, 3),
                "p_hypergeom": round(hypergeom_tail(k - 1, total, len(genes)), 4) if total else 1.0,
            }
        report["arms"][arm.name] = row
    # protocol-level composition: per panel, how many arms vote up vs down
    comp = {}
    for name, genes in PANELS.items():
        votes = {}
        for g in genes:
            up = sum(1 for r in report["arms"].values() if g in r["panels"][name]["up"])
            dn = sum(1 for r in report["arms"].values() if g in r["panels"][name]["down"])
            if up or dn:
                votes[g] = {"up": up, "down": dn}
        comp[name] = votes
    report["protocol_composition"] = comp
    (root / "score.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"arms": {k: {"repeats": v["repeats"], "up": v["consensus_up"],
                                   "down": v["consensus_down"]}
                               for k, v in report["arms"].items()},
                      "panel_votes": comp}, indent=2))
    print(f"wrote {root/'score.json'}")
    return 0


# ------------------------------------------------------------------- self-test

def demo() -> int:
    # prompt shape: labels present, in order, units explicit
    p = build_prompt(drug_text("adrenochrome", 5.0), "A B C", "A B D")
    order = [p.index(x) for x in ("Examine how", "Drug name:", "Drug SMILES:",
                                  "Concentration: 5 uM", "Source: A B C",
                                  "Mean Global prediction: A B D", "Target:")]
    assert order == sorted(order), "prompt sections out of order"
    assert "[[C@H]]" not in p and "[Cl-]" in drug_text("methylene_blue", 1.0)
    assert "5.0 uM" not in p and "5 uM" in p

    # parse + weights
    r = parse_response("+NQO1 -MYC +HMOX1")
    assert r["NQO1"] > r["HMOX1"] > 0 > r["MYC"], r

    # identical repeats -> strong consensus on one gene only
    same = [{"NQO1": 1.0, "MYC": -1.0} for _ in range(5)]
    c = consensus(same)
    assert c.get("NQO1", 0) > 0 and c.get("-MYC", 0) > 0, c
    # a gene that flips sign every repeat must not survive
    flip = [{"IL6": 1.0} if i % 2 else {"IL6": -1.0} for i in range(4)]
    assert not consensus(flip).get("IL6"), consensus(flip)

    # hypergeometric: all 7 panel genes hit out of 7 picks is surprising
    assert hypergeom_tail(7, 7, 7) < 1e-6
    assert hypergeom_tail(0, 7, 7) == 1.0

    # top_sentence keeps only positive values, ranked
    assert top_sentence([0, 3, 1], ["A", "B", "C"], 2) == "B C"
    print("self-test ok")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    e = sub.add_parser("emit")
    e.add_argument("--data-dir", default="~/.cache/cellgemma")
    e.add_argument("--dataset", default="tahoe", choices=["tahoe", "k562"])
    e.add_argument("--cell", type=int, default=0)
    e.add_argument("--out", default="src/tasks/cellgemma_adrenochrome/prompts")
    s = sub.add_parser("score")
    s.add_argument("--repeats-dir", required=True)
    a = ap.parse_args()
    if a.self_test:
        return demo()
    if a.cmd == "emit":
        return cmd_emit(a)
    if a.cmd == "score":
        return cmd_score(a)
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
