// Data loading + derived lookup structures. Single top-level await entry point.

import { EDGE_CONTEXT_SHARDS, edgeContextKey, edgeContextShard } from './edge-context.js';

const GITHUB_BASE = 'https://github.com/jkuo45/llm-wiki-jk/blob/dev/';

// JSON data files live in web/public/data/ (kept out of the app root so the
// root only holds code, assets, and config). Resolved against the Vite base
// URL so it works in dev, preview, and the bundled production build.
const DATA_BASE = import.meta.env.BASE_URL + 'data/';

// Cache busting: the rebuild script writes data/version.json containing a
// content hash. The tiny version file is fetched with a no-cache query
// string; the larger data files then use the hash (stable within a build, so
// browsers can cache them across visits) instead of Date.now(), which forced
// re-downloading ~11 MB on every page load.
// Edge context sidecar cache lives with its loader further down (sharded).

let CACHE_HASH = '';

// Graph build identity (from data/version.json) shown in the home-page footer.
export const BUILD_INFO = { hash: '', generated: '', datasets: null };

async function loadCacheTag() {
  try {
    const resp = await fetch(DATA_BASE + 'version.json?x=' + Date.now());
    if (resp.ok) {
      const v = await resp.json();
      CACHE_HASH = (v && (v.hash || v.tag || v.generated)) || '';
      if (v) {
        BUILD_INFO.hash = v.hash || '';
        BUILD_INFO.generated = v.generated || '';
        BUILD_INFO.datasets = (v && v.datasets) || null;
      }
    }
  } catch (e) {
    /* version.json missing -> fall back to Date.now() busting below */
  }
}

// Lenient fetch: optional artifacts (translations, traces, registries…) fall
// back to null and the app boots with degraded content.
async function getJSON(name, logName) {
  try {
    const q = CACHE_HASH ? ('?v=' + CACHE_HASH) : ('?v=' + Date.now());
    const resp = await fetch(DATA_BASE + name + q);
    if (!resp.ok) throw new Error(`${resp.status} ${resp.statusText} for ${name}`);
    return await resp.json();
  } catch (e) {
    console.warn(`Could not load ${logName}:`, e);
    return null;
  }
}

// Edges ship int-encoded {ids, labels, edges: [[f, t, labelIdx, score, weight?]]}
// (scripts/lib/graph_common.py encode_edges) — decode back to the plain
// {from, to, label, confidence, confidence_score, weight} objects the rest of
// the app expects. confidence is derived, not stored (score >= 0.7 rule).
function decodeEdges(doc) {
  if (Array.isArray(doc)) return doc; // legacy list form
  if (!doc || !Array.isArray(doc.edges)) return [];
  return doc.edges.map((row) => ({
    from: doc.ids[row[0]],
    to: doc.ids[row[1]],
    label: doc.labels[row[2]],
    confidence: row[3] >= 0.7 ? 'EXTRACTED' : 'AMBIGUOUS',
    confidence_score: row[3],
    weight: row.length > 4 ? row[4] : row[3],
  }));
}

// Strict fetch: critical-path files (nodes/edges/legend/graph-meta) must
// load or the app has nothing to show — surface a real error instead of
// silently rendering an empty graph.
async function getJSONRequired(name, logName) {
  const data = await getJSON(name, logName);
  if (data == null) {
    throw new Error(`Required dataset "${logName}" (${name}) failed to load — ` +
      'check the network tab / data deployment.');
  }
  return data;
}

// ---------------------------------------------------------------------------
// Critical path vs deferred load
//
// First paint needs: nodes, edges, legend, graph metadata, translations,
// i18n coverage, traces, article/task registries, and predicates. The full
// graph.json (9.5 MB) is NOT loaded — its node array merely duplicated the
// descriptions already present in nodes.json, and only its small `metadata`
// block was consumed (now split into graph-meta.json, ~25 KB).
//
// MANIFEST (~0.5 MB) is deferred: it is only used to resolve GitHub source
// URLs at runtime (hover/click tooltips), so its lookup maps are built
// lazily on first use once the background fetch completes.
// ---------------------------------------------------------------------------
async function loadAllData() {
  const status = document.getElementById('load-status');
  if (status) status.textContent = 'Loading data...';
  await loadCacheTag();
  // The critical path fetches only the core files of the ACTIVE dataset
  // (mode from the URL hash). In wiki/triples mode the combined nodes.json /
  // edges.json (~22 MB raw) are never consumed — the mode toggle reloads the
  // page with the other mode's files — so they are skipped entirely.
  const mode = DATASET_MODE;
  const prefix = mode === 'triples' ? 'triples-' : mode === 'wiki' ? 'wiki-' : '';
  const [RAW_NODES, RAW_EDGES, LEGEND, GRAPH_META, TRANSLATIONS, TRACES, ARTICLES, TASKS, WIKI, PREDICATES, SUGGESTED_PROMPTS] = await Promise.all([
    getJSONRequired(prefix + 'nodes.json', 'nodes'),
    getJSONRequired(prefix + 'edges.json', 'edges'),
    getJSONRequired(prefix + 'legend.json', 'legend'),
    getJSONRequired(prefix + 'graph-meta.json', 'graph-meta'),
    getJSON('translations-zh-TW.json', 'translations'),
    getJSON('query.json', 'traces'),
    getJSON('articles.json', 'articles'),
    getJSON('tasks.json', 'tasks'),
    getJSON('wiki.json', 'wiki'),
    getJSON('predicates-zh-TW.json', 'predicates'),
    getJSON('suggested-prompts.json', 'suggested-prompts'),
  ]);
  return {
    RAW_NODES: RAW_NODES || [],
    RAW_EDGES: decodeEdges(RAW_EDGES),
    LEGEND: LEGEND || [],
    GRAPH_META: GRAPH_META || {},
    TRANSLATIONS: TRANSLATIONS || {},
    TRACES: TRACES || [],
    ARTICLES: ARTICLES || [],
    TASKS: (TASKS && TASKS.tasks) || [],
    WIKI: (WIKI && WIKI.wiki) || [],
    PREDICATES: PREDICATES || {},
    SUGGESTED_PROMPTS: SUGGESTED_PROMPTS || {},
  };
}

// ---------------------------------------------------------------------------
// Dataset mode: triples | wiki | combined
//
// The vault yields two graphs that share node ids by norm(label): the triples
// graph (from _triples.json extractions) and the wiki graph (from Obsidian
// [[wikilinks]]). The deployed viewer can show either, or their union. The
// mode is read from the URL hash (`mode=wiki`) so it is shareable/restorable.
// ---------------------------------------------------------------------------
export const DATASET_MODE = getMode();

function getMode() {
  const params = new URLSearchParams(location.hash.replace(/^#\/?/, ""));
  const m = params.get("mode");
  return m === "wiki" || m === "triples" ? m : "combined"; // combined is default
}

export const DATASET_LABELS = {
  triples: "Triples graph (extracted relations)",
  wiki: "Wiki graph (Obsidian wikilinks)",
  combined: "Combined (triples + wiki)", // default dataset
};

// Source-specific datasets use the descriptive `triples-*` / `wiki-*` files;
// the canonical nodes.json / edges.json / ... is the combined dataset. The
// ACTIVE dataset's files are fetched directly in loadAllData() (mode-prefixed
// paths), so no second fetch is needed here.

// Live bindings: importers see reassigned values because they reference the
// exported name directly (no destructuring-into-const at their top level).
export let RAW_NODES = [];
export let RAW_EDGES = [];
export let LEGEND = [];
export let GRAPH_META = {};
export let MANIFEST = {};
export let TRACES = [];
export let TRANSLATIONS = {};
export let ARTICLES = [];
export let TASKS = [];
export let WIKI = [];
export let PREDICATES = {};
export let SUGGESTED_PROMPTS = {}; // suggested chat prompts, keyed by UI language

// Boot failure surface: when a critical dataset fails, DATA_ERROR carries the
// error and every export below keeps its empty default — all importing modules
// still evaluate, and graph.js renders the boot error/retry UI instead of a
// silently empty graph. (A thrown top-level await would kill the whole module
// graph and leave nothing able to show an error.)
export let DATA_ERROR = null;

let loaded;
try {
  loaded = await loadAllData();
} catch (err) {
  console.error('[data] critical dataset failed:', err);
  DATA_ERROR = err;
  loaded = null;
}

RAW_NODES = loaded ? loaded.RAW_NODES : [];
RAW_EDGES = loaded ? loaded.RAW_EDGES : [];
LEGEND = loaded ? loaded.LEGEND : [];
GRAPH_META = loaded ? loaded.GRAPH_META : {};
TRANSLATIONS = loaded ? loaded.TRANSLATIONS : {};
TRACES = loaded ? loaded.TRACES : [];
ARTICLES = loaded ? loaded.ARTICLES : [];
TASKS = loaded ? loaded.TASKS : [];
WIKI = loaded ? loaded.WIKI : [];
PREDICATES = loaded ? loaded.PREDICATES : {};
SUGGESTED_PROMPTS = loaded ? loaded.SUGGESTED_PROMPTS : {};

// The active dataset (triples / wiki / combined, from the URL-hash mode) was
// already fetched by loadAllData(); RAW_NODES / RAW_EDGES / LEGEND /
// GRAPH_META describe it directly, so the derived lookup structures below
// always describe the active dataset (and core.js builds the scene from
// them).
console.log(`[dataset] mode=${DATASET_MODE}: ${RAW_NODES.length} nodes, ${RAW_EDGES.length} edges`);

// Fetch the heavier manifest in the background — it is not needed for first
// paint, only for source-link resolution at runtime.
loadCacheTag().then(() => {
  const q = CACHE_HASH ? ('?v=' + CACHE_HASH) : ('?v=' + Date.now());
  return fetch(DATA_BASE + 'manifest.json' + q);
}).then(r => r.ok ? r.json() : null).then(m => { if (m) MANIFEST = m; }).catch(() => {});

// Node descriptions in the background too (non-critical for first paint).
loadNodeDesc().catch(() => {});

// ------------------------------------------------------------
// Lazy analysis artifacts — fetched on first Graph-mode open rather
// than at page load. roles-meta.json (~1 KB) carries the role rule
// catalog + live thresholds; link-prediction.json holds the
// Adamic-Adar missing-link candidates and god-node PPR profiles
// emitted by scripts/analysis/link_prediction.py.
// ------------------------------------------------------------
let ROLES_META = null;
export async function loadRolesMeta() {
  if (ROLES_META) return ROLES_META;
  // Role Explorer is mode-aware: triples -> triples roles, wiki -> wiki roles,
  // combined (default) -> canonical roles.
  const name = DATASET_MODE === 'triples' ? 'triples-roles-meta.json'
    : DATASET_MODE === 'wiki' ? 'wiki-roles-meta.json'
    : 'roles-meta.json';
  ROLES_META = (await getJSON(name, 'roles-meta')) || {};
  return ROLES_META;
}

let LINK_PREDICTION = null;

// Edge evidence prose ships as <prefix>edge-context-NN.json shards (NN = the
// FNV-1a bucket of the edge key — see edge-context.js, mirrored by
// scripts/lib/graph_common.py `edge_context_shard`). One file for the whole
// graph was 23 MB raw / 7.9 MB over the wire: opening a single edge card on a
// phone pulled all of it, and the parse spiked the heap by ~40 MB. Sharded, a
// card fetches ~1/64 of that and only the prose it shows is ever transferred.
const EDGE_CONTEXT = { shards: new Map(), pending: new Map(), failed: new Set() };

function edgeContextFile(shard) {
  const prefix = DATASET_MODE === 'triples' ? 'triples-'
    : DATASET_MODE === 'wiki' ? 'wiki-'
    : '';
  return `${prefix}edge-context-${String(shard).padStart(2, '0')}.json`;
}

export function loadEdgeContextShard(shard) {
  if (EDGE_CONTEXT.shards.has(shard)) return Promise.resolve(EDGE_CONTEXT.shards.get(shard));
  if (!EDGE_CONTEXT.pending.has(shard)) {
    const q = CACHE_HASH ? ('?v=' + CACHE_HASH) : ('?v=' + Date.now());
    EDGE_CONTEXT.pending.set(shard, fetch(DATA_BASE + edgeContextFile(shard) + q)
      .then((r) => (r.ok ? r.json() : null))
      .catch((e) => { console.warn('Could not load edge-context shard:', e); return null; })
      .then((m) => {
        EDGE_CONTEXT.pending.delete(shard);
        if (m === null) {
          // Failed: not cached, so the next card open retries it.
          EDGE_CONTEXT.failed.add(shard);
          return {};
        }
        EDGE_CONTEXT.failed.delete(shard);
        EDGE_CONTEXT.shards.set(shard, m);
        return m;
      }));
  }
  return EDGE_CONTEXT.pending.get(shard);
}

// Load the shard holding this edge's prose and return the entry (or null).
export async function loadEdgeContextFor(edge) {
  const key = edgeContextKey(edge);
  const map = await loadEdgeContextShard(edgeContextShard(key));
  return map[key] || null;
}

export function getEdgeContext(edge) {
  const key = edgeContextKey(edge);
  const shard = EDGE_CONTEXT.shards.get(edgeContextShard(key));
  return shard ? shard[key] || null : null;
}

export function isEdgeContextLoaded(edge) {
  return EDGE_CONTEXT.shards.has(edgeContextShard(edgeContextKey(edge)));
}

// True when the shard holding this edge's prose failed to download (the card
// shows a retry affordance instead of silently rendering an empty context).
export function edgeContextFailed(edge) {
  return EDGE_CONTEXT.failed.has(edgeContextShard(edgeContextKey(edge)));
}

// Node descriptions (~4.6 MB of prose) are split out of nodes.json into a
// lazy <prefix>node-desc.json sidecar ({id: {en, zh}}) — the same pattern as
// the edge-context sidecars above. Kicked off in the background right after
// boot (like the manifest fetch); description consumers degrade to a
// GitHub-note hint until it lands.
const NODE_DESC = { loaded: false, promise: null };

export async function loadNodeDesc() {
  if (!NODE_DESC.promise) {
    const name = DATASET_MODE === 'triples' ? 'triples-node-desc.json'
      : DATASET_MODE === 'wiki' ? 'wiki-node-desc.json'
      : 'node-desc.json';
    NODE_DESC.promise = getJSON(name, 'node-desc').then((descMap) => {
      if (descMap) {
        for (const [nid, entry] of Object.entries(descMap)) {
          const nd = nodeMap.get(nid);
          if (!nd) continue;
          if (entry.en) nd.description = entry.en;
          if (entry.zh) nd.description_zh_TW = entry.zh;
        }
        rebuildDescriptionMaps();
      }
      NODE_DESC.loaded = true;
      return descMap;
    });
  }
  return NODE_DESC.promise;
}

export function isNodeDescLoaded() {
  return NODE_DESC.loaded;
}

export async function loadLinkPrediction() {
  if (LINK_PREDICTION) return LINK_PREDICTION;
  const empty = { params: {}, summary: {}, candidates: [], ppr_similar: {} };
  const name = DATASET_MODE === 'triples' ? 'link-prediction.json' : 'wiki-link-prediction.json';
  LINK_PREDICTION = (await getJSON(name, 'link-prediction')) || empty;
  return LINK_PREDICTION;
}

// ------------------------------------------------------------
// Derived lookup structures (built from RAW_NODES / RAW_EDGES so the
// 9.5 MB graph.json is no longer required for descriptions).
// ------------------------------------------------------------
export const nodeMap = new Map();
RAW_NODES.forEach(n => nodeMap.set(n.id, n));

export const descriptionMap = new Map();
export const descriptionZhMap = new Map();
export const descByLabel = new Map();
export const descByLabelZh = new Map();

// (Re)build the description lookups from RAW_NODES. Runs once at boot
// (empty until the sidecar lands, or populated if nodes.json ever carries
// inline descriptions again) and again when loadNodeDesc() resolves.
function rebuildDescriptionMaps() {
  descriptionMap.clear();
  descriptionZhMap.clear();
  descByLabel.clear();
  descByLabelZh.clear();
  RAW_NODES.forEach(n => {
    if (n.description) {
      descriptionMap.set(n.id, n.description);
      if (!descByLabel.has(n.label)) descByLabel.set(n.label, n.description);
      const lower = n.label.toLowerCase();
      if (!descByLabel.has(lower)) descByLabel.set(lower, n.description);
    }
    const zh = n.description_zh_TW;
    if (zh && zh !== n.description) {
      descriptionZhMap.set(n.id, zh);
      if (!descByLabelZh.has(n.label)) descByLabelZh.set(n.label, zh);
      const lower = n.label.toLowerCase();
      if (!descByLabelZh.has(lower)) descByLabelZh.set(lower, zh);
    }
  });
}

rebuildDescriptionMaps();

// Localize a relationship predicate for display in the zh UI. Falls back to
// the English predicate when untranslated. Hand-maintained in
// web/data/predicates-zh-TW.json.
export function predicateZh(pred) {
  if (!pred) return pred;
  return PREDICATES[pred] || PREDICATES[pred.replace(/_/g, ' ')] || pred;
}

export const adjacency = new Map();
RAW_EDGES.forEach(e => {
  if (!adjacency.has(e.from)) adjacency.set(e.from, []);
  if (!adjacency.has(e.to)) adjacency.set(e.to, []);
  adjacency.get(e.from).push({ target: e.to, edge: e });
  adjacency.get(e.to).push({ target: e.from, edge: e });
});

// Case-insensitive basename -> exact manifest path, so note links survive
// label/file-name case differences. Built lazily once MANIFEST has loaded.
let _manifestMapsBuilt = false;
const fileToPath = new Map();
const fileToPathLower = new Map();
function ensureManifestMaps() {
  if (_manifestMapsBuilt || !MANIFEST) return;
  Object.keys(MANIFEST).forEach(p => {
    if (p.endsWith('.md')) fileToPath.set(p.split('/').pop(), p);
  });
  Object.keys(MANIFEST).forEach(p => {
    if (p.endsWith('.md')) {
      const base = p.split('/').pop();
      const lower = base.toLowerCase();
      if (!fileToPathLower.has(lower)) fileToPathLower.set(lower, p);
    }
  });
  _manifestMapsBuilt = true;
}

export function githubSourceUrl(sourceFile) {
  ensureManifestMaps();
  const fullPath = fileToPath.get(sourceFile);
  return GITHUB_BASE + (fullPath ? 'src/' + fullPath : sourceFile);
}

// GitHub URL of the wiki note for a node label, when a matching note file
// exists in the manifest ('' otherwise).
export function noteUrl(label) {
  ensureManifestMaps();
  const p = fileToPath.get(label + '.md') || fileToPathLower.get((label + '.md').toLowerCase());
  return p ? GITHUB_BASE + 'src/' + p : '';
}
