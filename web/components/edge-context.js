// Edge-prose sidecar addressing — shared by the data loader and its tests.
//
// The edge-prose sidecar is split into <prefix>edge-context-NN.json shards.
// The bucket for an edge is FNV-1a (32-bit) over the JSON key, so the
// browser can ask for exactly the shard holding the edge it is showing.
//
// This file must stay in sync with `edge_context_shard()` in
// scripts/lib/graph_common.py — tests/test_web_edge_context.py checks that
// both implementations agree on the same keys.

export const EDGE_CONTEXT_SHARDS = 64;

// Key for one edge's prose entry (matches the Python builder's
// json.dumps([from, to], ensure_ascii=False, separators=(",", ":"))).
export function edgeContextKey(edge) {
  return JSON.stringify([edge.from, edge.to]);
}

const encoder = new TextEncoder();

// FNV-1a (32-bit) over the UTF-8 key.
export function edgeContextShard(key) {
  let h = 2166136261;
  for (const b of encoder.encode(key)) {
    h = Math.imul(h ^ b, 16777619) >>> 0;
  }
  return h % EDGE_CONTEXT_SHARDS;
}
