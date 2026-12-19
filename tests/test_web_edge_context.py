"""Edge-prose sidecar sharding: Python/JS parity + shard placement.

The browser fetches one <prefix>edge-context-NN.json shard per edge view, so
the Python builder and the JS loader must agree on the bucket for a given
edge key — and every entry must sit in the shard its key hashes to.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from scripts.lib.graph_common import (  # noqa: E402
    EDGE_CONTEXT_SHARDS,
    edge_context_shard,
    read_edge_context_shards,
    write_edge_context_shards,
)

DATA_DIR = REPO_ROOT / "web" / "public" / "data"
SAMPLE_KEYS = [
    '["sirt3","adrenochrome"]',
    '["cytoplasmic_chromatin_fragments","sahf"]',
    '["nad+","sirt1"]',
    '["mitophagy","nf-κb"]',
    '["a","b"]',
]


def test_shards_constant_is_shared():
    js = (REPO_ROOT / "web" / "components" / "edge-context.js").read_text(encoding="utf-8")
    assert f"EDGE_CONTEXT_SHARDS = {EDGE_CONTEXT_SHARDS}" in js


@pytest.mark.skipif(shutil.which("node") is None, reason="node not available")
def test_python_and_js_agree_on_the_bucket():
    script = (
        "import { edgeContextShard } from './web/components/edge-context.js';"
        "const keys = JSON.parse(process.argv[1]);"
        "console.log(JSON.stringify(keys.map(edgeContextShard)));"
    )
    out = subprocess.run(
        ["node", "--input-type=module", "-e", script, json.dumps(SAMPLE_KEYS)],
        cwd=REPO_ROOT, capture_output=True, text=True, check=True,
    )
    js_shards = json.loads(out.stdout)
    py_shards = [edge_context_shard(k) for k in SAMPLE_KEYS]
    assert js_shards == py_shards


def test_every_entry_sits_in_the_shard_its_key_hashes_to():
    """Rebuild the shards into a temp dir and compare with the committed ones.

    Catches a build/loader drift: an entry written to shard 03 while the
    browser looks for it in shard 07 would silently render no context.
    """
    import tempfile

    for prefix in ("", "wiki-", "triples-"):
        merged = read_edge_context_shards(DATA_DIR, prefix)
        if prefix == "":
            assert merged, "combined edge-context shards are missing or empty"
        if not merged:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            write_edge_context_shards(tmp_dir, prefix, merged)
            for i in range(EDGE_CONTEXT_SHARDS):
                name = f"{prefix}edge-context-{i:02d}.json"
                committed = DATA_DIR / name
                assert committed.exists(), f"missing shard {name}"
                on_disk = json.loads(committed.read_text(encoding="utf-8"))
                rebuilt = json.loads((tmp_dir / name).read_text(encoding="utf-8"))
                assert on_disk == rebuilt, f"{name} does not match a fresh re-shard"
                for key in on_disk:
                    assert edge_context_shard(key) == i, f"{key} is in the wrong shard"


def test_no_monolithic_sidecar_is_shipped():
    """The 23 MB single file is what broke mobile; it must not come back."""
    for name in ("edge-context.json", "wiki-edge-context.json", "triples-edge-context.json"):
        assert not (DATA_DIR / name).exists(), f"{name} should be sharded"
