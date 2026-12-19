import argparse
import glob
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
from collections import OrderedDict
from datetime import datetime, timedelta
from pathlib import Path

try:
    from scripts.triples.normalize import norm  # canonical node id (stdlib-only)
    from scripts.lib.graph_common import decode_edges  # int-encoded edges -> list
except ModuleNotFoundError:  # direct `python3 scripts/vault/readme_counts.py` run
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from scripts.triples.normalize import norm
    from scripts.lib.graph_common import decode_edges


def format_number(n):
    """Return an integer formatted with thousands separators (e.g. 12,345)."""
    return f"{n:,}"


def get_git_commit_date(filepath, repo_root):
    """Get the last commit date for a file from git history."""
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%aI", "--", filepath],
            capture_output=True,
            text=True,
            cwd=repo_root,
        )
        if result.returncode == 0 and result.stdout.strip():
            return datetime.fromisoformat(result.stdout.strip())
    except Exception:
        pass
    return None


def format_size(size_bytes):
    """Return a file size string in MB only."""
    return f"{size_bytes / (1024**2):.2f} MB"


def get_timestamp():
    # Using local timezone with astimezone() as requested.
    # The project timestamp format is %d_%b_%Y %I:%M %p %Z
    now = datetime.now().astimezone()
    return now.strftime("%d_%b_%Y %I:%M %p %Z").upper()


def count_words(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            return len(content.split())
    except Exception:
        return 0


# --- Reader card stats --------------------------------------------------------
MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)|!\[\[[^\]]*\]\]")
MD_LINK_RE = re.compile(r"\[\[[^\]]+\]\]|\[[^\]]+\]\([^)]+\)")
MERMAID_FENCE_RE = re.compile(r"^```mermaid[ \t]*\r?$", re.MULTILINE)
MERMAID_DIV_RE = re.compile(r"<div[^>]*class=[\"'][^\"']*mermaid")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LATIN_WORD_RE = re.compile(r"[A-Za-z0-9]+")
# HTML card stats: script/style carry huge irrelevant token counts (three.js
# pages especially), so they go before tag stripping.
HTML_SCRIPT_RE = re.compile(
    r"<(?:script|style)[^>]*>.*?</(?:script|style)>", re.DOTALL | re.IGNORECASE
)
HTML_TAG_RE = re.compile(r"<[^>]+>")
HTML_IMG_RE = re.compile(r"<img\b", re.IGNORECASE)
HTML_LINK_RE = re.compile(r"<a\b[^>]*href\s*=", re.IGNORECASE)
MERMAID_CLASS_RE = re.compile(r"class=[\"'][^\"]*mermaid", re.IGNORECASE)
# Real diagram SVGs carry role="img" (+aria-label); the 24x24 toolbar icons
# and the per-page 100x100 logo SVG don't, so role discriminates cleanly.
SVG_DIAG_RE = re.compile(r"<svg\b[^>]*\brole\s*=\s*[\"']img[\"']", re.IGNORECASE)
# Interactive figures (three.js scenes, canvas charts) render via a static
# <canvas> tag; counted after script stripping, so JS-created canvases
# (createElement('canvas')) don't match.
HTML_CANVAS_RE = re.compile(r"<canvas\b", re.IGNORECASE)
# Figures drawn at runtime: the page ships an empty
# <div class="fig-canvas" id="..."></div> host and JS fills it via
# svgRoot()/canvas. There is nothing inline to match, so these were
# invisible to the counter. Requiring the host to be *empty* is what keeps
# the rule additive: on pages that inline their <svg role="img"> inside the
# host, the host has children and does not match, so the figure is still
# counted exactly once by SVG_DIAG_RE. Matched after script stripping, so a
# string literal in JS that looks like a host tag cannot inflate the total.
FIG_HOST_RE = re.compile(
    r"<div\b[^>]*class=[\"'][^\"']*\bfig-canvas\b[^\"']*[\"'][^>]*>\s*</div>",
    re.IGNORECASE,
)


def _word_count(text):
    """Raw word count shared by md/html stats: latin tokens + CJK chars."""
    return len(CJK_RE.findall(text)) + len(
        LATIN_WORD_RE.findall(CJK_RE.sub(" ", text))
    )


def _stats(words, images, links, diagrams):
    return {"words": words, "images": images, "links": links, "diagrams": diagrams}


def content_stats(filepath):
    """Card stats for one markdown file: {words, images, links, diagrams}.

    Raw word count = latin tokens + CJK characters (frontmatter stripped);
    images/links counted with image syntax removed first so an image never
    leaks into the links total. HTML embedded in markdown (`<figure><img>`,
    `<a href>` — how task exports embed photos) counts alongside the md
    syntax. diagrams = ```mermaid fences + <div class="mermaid"> blocks.
    Missing files return zeros.
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return _stats(0, 0, 0, 0)
    text = FRONTMATTER_RE.sub("", text, count=1)
    images = len(MD_IMAGE_RE.findall(text)) + len(HTML_IMG_RE.findall(text))
    links = (len(MD_LINK_RE.findall(MD_IMAGE_RE.sub("", text)))
             + len(HTML_LINK_RE.findall(text)))
    diagrams = len(MERMAID_FENCE_RE.findall(text)) + len(MERMAID_DIV_RE.findall(text))
    return _stats(_word_count(text), images, links, diagrams)


def html_content_stats(filepath):
    """Same card stats for one static HTML article page: <img> images,
    <a href> links, diagrams = class=...mermaid blocks + inline <svg
    role="img"> figures + <canvas> scenes (three.js / 2-D canvas figures;
    UI icon SVGs excluded) + empty <div class="fig-canvas"> hosts that JS
    fills at runtime, words from visible text (script/style stripped
    first, then remaining tags). Missing = zeros.
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return _stats(0, 0, 0, 0)
    text = HTML_SCRIPT_RE.sub(" ", text)
    images = len(HTML_IMG_RE.findall(text))
    links = len(HTML_LINK_RE.findall(text))
    diagrams = (len(MERMAID_CLASS_RE.findall(text))
                + len(SVG_DIAG_RE.findall(text))
                + len(HTML_CANVAS_RE.findall(text))
                + len(FIG_HOST_RE.findall(text)))
    words = _word_count(HTML_TAG_RE.sub(" ", text))
    return _stats(words, images, links, diagrams)


def build_articles_stats(args):
    """Emit web/public/data/articles-stats.json keyed by article id —
    per-card stats from the HTML pages listed in the hand-maintained
    articles.json registry (registry itself stays hand-edited). EN page
    wins, zh-TW fills the gap; articles without a readable page are skipped.
    """
    reg_path = os.path.join(args.web_data_dir, "articles.json")
    try:
        with open(reg_path, "r", encoding="utf-8") as f:
            registry = json.load(f)
    except (OSError, ValueError) as e:
        print(f"Warning: could not read {reg_path}: {e}")
        return
    public_dir = os.path.dirname(os.path.abspath(args.web_data_dir))
    stats = {}
    for a in registry:
        langs = a.get("langs") or {}
        page = ((langs.get("en-US") or {}).get("path")
                or (langs.get("zh-TW") or {}).get("path") or "")
        if not page or not a.get("id"):
            continue
        stats[a["id"]] = html_content_stats(os.path.join(public_dir, page))
    out_path = os.path.join(args.web_data_dir, "articles-stats.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"generated": get_timestamp(), "stats": stats}, f,
                  ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Wrote {out_path} ({len(stats)} articles)")


MARKER_RE = re.compile(
    r"<!--\s*GENERATED:\s*(\w+)\s*-->\n.*?\n<!--\s*END\s+GENERATED:\s*\1\s*-->",
    re.DOTALL,
)


def make_marker_block(name, content):
    return f"<!-- GENERATED: {name} -->\n{content}\n<!-- END GENERATED: {name} -->"


def update_section(existing, name, content):
    block = make_marker_block(name, content)
    pattern = re.compile(
        rf"<!--\s*GENERATED:\s*{re.escape(name)}\s*-->\n.*?\n<!--\s*END\s+GENERATED:\s*{re.escape(name)}\s*-->",
        re.DOTALL,
    )
    if pattern.search(existing):
        return pattern.sub(block, existing, count=1)
    return existing.rstrip() + "\n\n" + block + "\n"


def has_markers(content):
    return bool(MARKER_RE.search(content))


def get_dir_size_and_count(directory):
    total_size = 0
    total_files = 0
    total_words = 0
    for dirpath, dirnames, filenames in os.walk(directory):
        # Optional: skip hidden directories like .git if any
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for f in filenames:
            if not f.startswith("."):
                fp = os.path.join(dirpath, f)
                if not os.path.islink(fp):
                    total_size += os.path.getsize(fp)
                    total_files += 1
                    if f.endswith(".md"):
                        total_words += count_words(fp)
    return total_files, total_size, total_words


# --- Web artifacts: task outputs for the reader panel -----------------------
# While building the README this script also emits web/public/data/tasks.json and
# copies task markdown into web/public/tasks/ so the site's reader can render them
# client-side. tasks.json mirrors articles.json's shape ({id, langs}) with a
# kind: "task" discriminator; dates prefer frontmatter, then git commit date,
# then filesystem mtime.

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
ZH_TW_SUFFIX_RE = re.compile(r"[_-]zh[-_]tw$", re.IGNORECASE)
EN_US_SUFFIX_RE = re.compile(r"[_-]en[-_]us$", re.IGNORECASE)


def parse_frontmatter(filepath):
    """Parse a simple YAML frontmatter block (scalar keys + flat lists)."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            head = f.read(8192)
    except Exception:
        return {}
    m = FRONTMATTER_RE.match(head)
    if not m:
        return {}
    props = {}
    key = None
    for line in m.group(1).splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- "):
            # Block sequence item ("tags:" then "- value"). YAML allows zero
            # indentation, so this must be recognised before the key test.
            item = stripped[2:].strip().rstrip(",").strip("\"'")
            if key is None or not item:
                continue
            if isinstance(props.get(key), list):
                props[key].append(item)
            elif props.get(key):
                props[key] = [props[key], item]
            else:
                props[key] = [item]
            continue
        if not line[:1] in (" ", "\t"):
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip()
            if value.startswith("[") and value.endswith("]"):
                inner = value[1:-1]
                props[key] = [
                    v.strip().strip("\"'") for v in inner.split(",") if v.strip()
                ]
            else:
                props[key] = value.strip("\"'") if value else []
        elif key is not None:
            item = re.sub(r"^-\s+", "", stripped).rstrip(",").strip("\"'")
            if not item:
                continue
            if isinstance(props[key], list):
                props[key].append(item)
            elif isinstance(props[key], str):
                # Folded multi-line scalar (description wrapped across source
                # lines): join continuation lines instead of dropping them.
                props[key] = (props[key] + " " + item).strip()
    return props


def parse_iso_date(value, fallback=None):
    """Parse a YYYY-MM-DD (or full ISO) string to an aware datetime."""
    try:
        return datetime.fromisoformat(str(value)[:10]).astimezone()
    except Exception:
        return fallback


def task_id_stem(basename):
    """Split a task filename stem into (logical id stem, language)."""
    stem = re.sub(r"\.md$", "", basename)
    lang = "en-US"
    if ZH_TW_SUFFIX_RE.search(stem):
        lang = "zh-TW"
        stem = ZH_TW_SUFFIX_RE.sub("", stem)
    else:
        # Strip an explicit en-US suffix too so pairs like
        # foo_en-US.md / foo_zh-TW.md group as one logical task.
        stem = EN_US_SUFFIX_RE.sub("", stem)
    return stem, lang


def scan_web_zh_tasks(args):
    """Scan hand-maintained zh-TW translations in web/public/tasks/zh-TW/.

    Translated task outputs are stored web-only (not in src/tasks), so they
    are discovered directly at their serving location and registered in
    tasks.json without being copied. Marked `in_place` so build_web_tasks
    skips the copy step for them.
    """
    out = []
    zh_dir = os.path.join(args.web_tasks_dir, "zh-TW")
    if not os.path.isdir(zh_dir):
        return out
    for dirpath, dirnames, filenames in os.walk(zh_dir):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for fname in sorted(filenames):
            if fname.endswith(".md") and not fname.startswith("."):
                fpath = os.path.join(dirpath, fname)
                mtime_dt = datetime.fromtimestamp(os.path.getmtime(fpath)).astimezone()
                out.append({
                    "datetime": mtime_dt,
                    "path": fpath,
                    "in_place": True,
                })
    return out


def build_web_tasks(task_data, args):
    """Emit web/public/data/tasks.json and copy task markdown into web/public/tasks/<lang>/."""
    # en-US content is fully generated from src/tasks: wipe it plus any stale
    # flat copies from older builds. web/public/tasks/zh-TW is hand-maintained
    # (translations are stored web-only) and must survive rebuilds.
    en_dir = os.path.join(args.web_tasks_dir, "en-US")
    if os.path.isdir(en_dir):
        shutil.rmtree(en_dir)
    if os.path.isdir(args.web_tasks_dir):
        for fname in os.listdir(args.web_tasks_dir):
            fp = os.path.join(args.web_tasks_dir, fname)
            if os.path.isfile(fp):
                os.remove(fp)
    os.makedirs(en_dir, exist_ok=True)

    groups = OrderedDict()
    copied = 0
    for t in task_data:
        basename = os.path.basename(t["path"])
        stem, lang = task_id_stem(basename)
        if t.get("in_place"):
            # Web-only zh-TW translations live under tasks/zh-TW/; the folder is
            # authoritative for language (filenames no longer carry a _zh-TW
            # suffix after the tasks/ reorganization), so don't rely on the
            # suffix-based detection in task_id_stem.
            lang = "zh-TW"
        fm = parse_frontmatter(t["path"])
        created_dt = parse_iso_date(fm.get("created"), t.get("datetime"))
        updated_dt = parse_iso_date(fm.get("updated"), t.get("datetime"))
        entry = {
            "title": fm.get("title") or stem,
            "description": fm.get("description", ""),
            "created": created_dt.date().isoformat() if created_dt else "",
            "updated": updated_dt.date().isoformat() if updated_dt else "",
            "tags": fm.get("tags") or [],
            # Raw filename (unquoted) so reader cards can show it directly.
            "filename": basename,
        }
        if t.get("in_place"):
            # zh-TW translations live only under web/public/tasks/zh-TW/ — already
            # at their serving location; register but do not copy. The path
            # relative to web/public/tasks already carries the zh-TW/ prefix.
            dest_rel = os.path.relpath(t["path"], args.web_tasks_dir)
        else:
            # Preserve topical subfolders (relative to src/tasks) under the
            # language dir: web/public/tasks/<lang>/<relative-subpath>.
            rel = os.path.relpath(t["path"], args.tasks_dir)
            dest_rel = os.path.join(lang, rel)
        entry["path"] = f"tasks/{urllib.parse.quote(dest_rel.replace(os.sep, '/'))}"
        # Card filename links to the source file in the repo (dev branch).
        gh = github_blob(args, t["path"])
        if gh:
            entry["github"] = gh
        group = groups.setdefault(
            stem, {"id": stem, "langs": {}}
        )
        # Group-level card stats: en-US wins (source path under src/tasks or
        # the web copy order below), zh only fills the gap — zh-only groups
        # never render anyway (the index requires langs['en-US']).
        if lang == "en-US" or "stats" not in group:
            group["stats"] = content_stats(t["path"])
        if lang not in group["langs"]:
            group["langs"][lang] = entry
        # `starred` is a group-level flag (like `active`): any language
        # variant marking it stars the logical task for both languages.
        if str(fm.get("starred", "")).lower() == "true":
            group["starred"] = True

        if t.get("in_place"):
            continue
        dest_path = os.path.join(args.web_tasks_dir, dest_rel)
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
        try:
            shutil.copy2(t["path"], dest_path)
            copied += 1
        except OSError as e:
            print(f"Warning: could not copy {t['path']}: {e}")

    ordered = sorted(
        groups.values(),
        key=lambda g: max(
            (l.get("updated") or "" for l in g["langs"].values()), default=""
        ),
        reverse=True,
    )
    n_tasks = len(ordered)  # real task outputs, before the index pseudo-entry
    # Index pseudo-entry (no markdown behind it): opened when the reader's
    # Task Outputs tab is clicked. Empty dates keep it out of the newest
    # sort position and the "Older" recency bucket.
    ordered.insert(
        0,
        {
            "id": "tasks-index",
            "kind": "task",
            "active": True,
            "langs": {
                "en-US": {
                    "title": "[index] task outputs",
                    "description": "Index of all task outputs, grouped by how recently they were modified.",
                    "created": "",
                    "updated": "",
                    "tags": [],
                    "path": "pages/tasks-index.html",
                },
                "zh-TW": {
                    "title": "任務輸出索引",
                    "description": "所有任務輸出的索引，依最後修改時間分組。",
                    "created": "",
                    "updated": "",
                    "tags": [],
                    "path": "pages/tasks-index.html",
                },
            },
        },
    )
    os.makedirs(args.web_data_dir, exist_ok=True)
    out_path = os.path.join(args.web_data_dir, "tasks.json")
    payload = {
        "generated": get_timestamp(),
        "tasks": ordered,
    }
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(
        f"Wrote {out_path} ({n_tasks} tasks, {copied} files copied to {args.web_tasks_dir}/)"
    )


# --- Web artifacts: wiki notes for the reader panel ---------------------------
# Mirror of the task-output flow above: entity notes are scored (recency +
# graph centrality + star + quality — see score_note) and registered in
# web/public/data/wiki.json, with the markdown copied into
# web/public/wiki/en-US/ (wiped + regenerated each run). The feed is the top
# --wiki-limit by score PLUS every note that has a zh-TW translation PLUS
# every entity note touched within --wiki-recent-days, so neither a translated
# note nor a freshly written one is dropped by a burst of new stubs.
# web/public/wiki/zh-TW is hand-maintained (translations are stored
# web-only) and must survive rebuilds, exactly like tasks zh-TW.
# Entities only: README/index and _document_* notes are excluded from the feed.

ISO_LINE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T")


def scan_web_zh_wiki(args):
    """Scan hand-maintained zh-TW translations in web/public/wiki/zh-TW/.

    Same contract as tasks: discovered at their serving location, registered
    without a copy step, and never wiped by a rebuild.
    """
    out = []
    zh_dir = os.path.join(args.web_wiki_dir, "zh-TW")
    if not os.path.isdir(zh_dir):
        return out
    for dirpath, dirnames, filenames in os.walk(zh_dir):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for fname in sorted(filenames):
            if fname.endswith(".md") and not fname.startswith("."):
                fpath = os.path.join(dirpath, fname)
                out.append({
                    "datetime": datetime.fromtimestamp(os.path.getmtime(fpath)).astimezone(),
                    "path": fpath,
                })
    return out


def fm_text(value):
    """Frontmatter value as one string (joined when the parser folded a list)."""
    if isinstance(value, list):
        return " ".join(str(v) for v in value)
    return str(value or "")


def stem_of(path):
    """Filename stem (no directory, no .md) — the wiki registry group id.

    Canonical filenames are unique across src/notes (see AGENTS.md), so the
    stem alone identifies a note in the reader feed.
    """
    return re.sub(r"\.md$", "", os.path.basename(path))


def scan_notes_for_web(notes_dir):
    """Entity-note .md files eligible for the wiki reader feed."""
    rows = []
    for dirpath, dirnames, filenames in os.walk(notes_dir):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for fname in sorted(filenames):
            if not fname.endswith(".md") or fname.startswith("."):
                continue
            if fname.lower() in ("readme.md", "index.md") or fname.startswith("_document_"):
                continue
            fpath = os.path.join(dirpath, fname)
            rows.append({
                "path": fpath,
                "datetime": datetime.fromtimestamp(os.path.getmtime(fpath)).astimezone(),
            })
    return rows


def batch_git_dates(subdir, repo_root):
    """Map of repo-relative path -> last commit date from ONE `git log` pass.

    Newest-first log, so the first date seen for a path wins. Used only for
    notes missing both frontmatter dates; git failure falls back to mtime.
    """
    dates = {}
    try:
        result = subprocess.run(
            ["git", "log", "--format=%aI", "--name-only", "--", subdir],
            capture_output=True,
            text=True,
            cwd=repo_root,
        )
        if result.returncode != 0:
            return dates
        cur = None
        for line in result.stdout.splitlines():
            line = line.strip()
            if not line:
                continue
            if ISO_LINE_RE.match(line):
                cur = line
            elif cur and line not in dates:
                dates[line] = cur
    except Exception:
        pass
    return dates


# --- Scored top-N selection for the wiki feed ---------------------------------
# Replaces the old pure newest-first slice with a composite score so graph hubs
# (SIRT1, SASP, ...) stay visible between bursts of note creation while fresh
# notes still surface quickly:
#
#   score = 0.50*recency + 0.35*centrality + 0.10*star + 0.05*quality
#
# recency    exp half-life decay on days since max(created, updated)
# centrality 0.5*log-norm(pagerank) + 0.3*log-norm(betweenness) +
#            0.2*log-norm(degree), each divided by the graph max; missing
#            roles file or unknown node -> 0 (recency alone still ranks it)
# star       frontmatter `starred: true` (bonus only — can still fall out)
# quality    norm(log(words)) so a one-line stub can't outrank a full note
#
# ponytail: no LLM/prompt judge here — the graph metrics already encode "which
# entities matter". Add a prompt-pass only if editorial overrides are wanted.

WIKI_LIMIT_DEFAULT = 50
WIKI_HALF_LIFE_DAYS = 60.0
WIKI_WEIGHTS_DEFAULT = (0.50, 0.35, 0.10, 0.05)
WIKI_RECENT_DAYS_DEFAULT = 30


def _parse_weights(s):
    parts = tuple(float(x) for x in s.split(","))
    if len(parts) != 4 or any(w < 0 for w in parts) or sum(parts) <= 0:
        raise argparse.ArgumentTypeError("need 4 non-negative comma-separated floats")
    return parts


def load_role_metrics(path):
    """id -> {pagerank, betweenness, degree} from node_roles.json; {} when absent."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            doc = json.load(f)
    except (OSError, ValueError):
        return {}
    out = {}
    for n in doc.get("nodes", []):
        if n.get("id"):
            out[n["id"]] = n.get("metrics") or {}
    return out


def _log_max(metrics_by_id, key):
    """max(log1p(metric)) over the graph — stable normalizer for one metric."""
    vals = [math.log1p(float(m.get(key) or 0)) for m in metrics_by_id.values()]
    return max(vals) if vals else 0.0


def centrality_of(metrics, log_maxima):
    """0..1 blended centrality for one node's metrics (0 when unknown)."""
    if not metrics:
        return 0.0
    parts = (("pagerank", 0.5), ("betweenness", 0.3), ("degree", 0.2))
    score = 0.0
    for key, weight in parts:
        hi = log_maxima.get(key, 0.0)
        if hi > 0:
            score += weight * min(1.0, math.log1p(float(metrics.get(key) or 0)) / hi)
    return score


def score_note(created_dt, updated_dt, words, starred, centrality,
                *, half_life=WIKI_HALF_LIFE_DAYS, weights=WIKI_WEIGHTS_DEFAULT,
                now=None):
    """Composite 0..1 reader score for one note."""
    now = now or datetime.now().astimezone()
    w_rec, w_cen, w_star, w_qual = weights
    days = max(0.0, (now - max(created_dt, updated_dt)).total_seconds() / 86400.0)
    recency = 0.5 ** (days / half_life)
    quality = min(1.0, math.log1p(max(0, words)) / math.log1p(5000))
    return (w_rec * recency + w_cen * centrality
            + w_star * (1.0 if starred else 0.0) + w_qual * quality)


def github_blob(args, path):
    """GitHub blob URL for a repo path on the configured branch; "" when the
    repo/branch are unknown (tests) or the path is outside the repo."""
    repo = getattr(args, "repo_url", "") or ""
    branch = getattr(args, "branch", "") or ""
    if not repo or not branch or os.path.isabs(path):
        return ""
    return f"{repo}/blob/{branch}/{urllib.parse.quote(path.replace(os.sep, '/'), safe='/')}"


def build_web_wiki(note_rows, args, repo_root):
    """Emit web/public/data/wiki.json and copy the selected notes into web/public/wiki/en-US/."""
    en_dir = os.path.join(args.web_wiki_dir, "en-US")
    if os.path.isdir(en_dir):
        shutil.rmtree(en_dir)
    os.makedirs(en_dir, exist_ok=True)

    # Resolve dates: frontmatter created/updated first, then git, then mtime.
    resolved = []
    for n in note_rows:
        fm = parse_frontmatter(n["path"])
        resolved.append({
            "src": n,
            "fm": fm,
            "created_dt": parse_iso_date(fm.get("created")),
            "updated_dt": parse_iso_date(fm.get("updated")),
        })
    missing = [r for r in resolved if r["created_dt"] is None and r["updated_dt"] is None]
    git_map = batch_git_dates(args.notes_dir, repo_root) if missing else {}
    for r in resolved:
        if r["created_dt"] is None and r["updated_dt"] is None:
            iso = git_map.get(os.path.relpath(r["src"]["path"], "."))
            fb = r["src"]["datetime"]
            if iso:
                try:
                    fb = datetime.fromisoformat(iso).astimezone()
                except ValueError:
                    pass
            r["created_dt"] = r["updated_dt"] = fb
        elif r["created_dt"] is None:
            r["created_dt"] = r["updated_dt"]
        elif r["updated_dt"] is None:
            r["updated_dt"] = r["created_dt"]

    # Score + rank, keep the top --wiki-limit. The cap bounds the reader
    # dropdown, the EN copies on disk, and the hand-maintained zh-TW set
    # (translations only need to cover the same capped notes). --wiki-no-score
    # restores the old pure newest-first order (weights -> recency only).
    roles = {} if args.wiki_no_score else load_role_metrics(args.wiki_roles)
    if not args.wiki_no_score and not roles:
        print(f"Warning: no role metrics at {args.wiki_roles} — scoring by recency only")
    log_maxima = {k: _log_max(roles, k) for k in ("pagerank", "betweenness", "degree")}
    weights = (1.0, 0.0, 0.0, 0.0) if args.wiki_no_score else args.wiki_weights
    now = datetime.now().astimezone()
    for r in resolved:
        fm = r["fm"]
        stem = re.sub(r"\.md$", "", os.path.basename(r["src"]["path"]))
        # Node id comes from the graph's canonical norm(label): try the filename
        # stem, then the frontmatter title (they normally agree).
        metrics = roles.get(norm(stem)) or roles.get(norm(fm_text(fm.get("title"))))
        r["score"] = score_note(
            r["created_dt"], r["updated_dt"],
            count_words(r["src"]["path"]),
            str(fm.get("starred", "")).lower() == "true",
            centrality_of(metrics, log_maxima),
            half_life=args.wiki_half_life, weights=weights, now=now,
        )
    ranked_all = sorted(
        resolved,
        key=lambda r: (r["score"], max(r["created_dt"], r["updated_dt"])),
        reverse=True,
    )
    # The cap bounds the reader dropdown and the EN copies on disk, not the
    # translations or fresh work: every note with a zh-TW sibling joins
    # regardless of rank, and so does any entity note touched within
    # --wiki-recent-days. Selection reads only src/notes +
    # web/public/wiki/zh-TW — never last run's wiki.json or the en-US
    # copies — so re-running is a fixpoint, not a growing set.
    zh_by_norm = {norm(stem_of(z["path"])): z for z in scan_web_zh_wiki(args)}
    recent_cutoff = (now - timedelta(days=args.wiki_recent_days)
                     if args.wiki_recent_days > 0 else None)
    def is_recent(r):
        return recent_cutoff is not None and max(r["created_dt"], r["updated_dt"]) >= recent_cutoff
    beyond = ranked_all[args.wiki_limit:]
    kept_zh = [r for r in beyond if norm(stem_of(r["src"]["path"])) in zh_by_norm]
    kept_recent = [r for r in beyond
                   if norm(stem_of(r["src"]["path"])) not in zh_by_norm and is_recent(r)]
    ranked = ranked_all[: args.wiki_limit] + kept_recent + kept_zh
    if kept_recent or kept_zh:
        print(f"wiki feed: {min(len(ranked_all), args.wiki_limit)} by score"
              + (f" + {len(kept_recent)} kept for recency (< {args.wiki_recent_days}d)"
                 if kept_recent else "")
              + (f" + {len(kept_zh)} kept for zh-TW translation" if kept_zh else ""))
    if ranked:
        names = [re.sub(r"\.md$", "", os.path.basename(r["src"]["path"]))
                 for r in ranked[:5]]
        top = ", ".join(f"{n}={r['score']:.3f}" for n, r in zip(names, ranked[:5]))
        print(f"wiki score top5: {top}")

    groups = OrderedDict()
    ranks = {}
    copied = 0
    for r in ranked:
        fm = r["fm"]
        basename = os.path.basename(r["src"]["path"])
        stem = re.sub(r"\.md$", "", basename)
        entry = {
            "title": fm_text(fm.get("title")) or stem,
            "description": fm_text(fm.get("description")),
            "created": r["created_dt"].date().isoformat(),
            "updated": r["updated_dt"].date().isoformat(),
            "tags": fm.get("tags") or [],
            "filename": basename,
        }
        rel = os.path.relpath(r["src"]["path"], args.notes_dir)
        dest_rel = os.path.join("en-US", rel)
        entry["path"] = f"wiki/{urllib.parse.quote(dest_rel.replace(os.sep, '/'))}"
        # Card filename links to the note's source in the repo (dev branch).
        gh = github_blob(args, os.path.join(args.notes_dir, rel))
        if gh:
            entry["github"] = gh
        group = groups.setdefault(stem, {"id": stem, "langs": {}})
        group["langs"]["en-US"] = entry
        # Group-level card stats (en-US source; the zh copy mirrors it closely
        # enough that one chip row per card is correct).
        group["stats"] = content_stats(r["src"]["path"])
        ranks[stem] = r["score"]
        if str(fm.get("starred", "")).lower() == "true":
            group["starred"] = True
        dest_path = os.path.join(args.web_wiki_dir, dest_rel)
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
        try:
            shutil.copy2(r["src"]["path"], dest_path)
            copied += 1
        except OSError as e:
            print(f"Warning: could not copy {r['src']['path']}: {e}")

    # Hand-maintained zh-TW translations (web-only) join their EN group by
    # canonical norm(stem), so renaming an EN note (M₁dG -> M1dG) keeps its
    # translation. Anything left over matches no eligible EN note and would
    # silently never render, so warn instead of dropping it quietly.
    groups_by_norm = {norm(g["id"]): g for g in groups.values()}
    for key, z in zh_by_norm.items():
        basename = os.path.basename(z["path"])
        group = groups_by_norm.get(key)
        if group is None:
            print(f"Warning: zh-TW note {basename} matches no EN note — "
                  f"dropped from the feed")
            continue
        fm = parse_frontmatter(z["path"])
        created_dt = parse_iso_date(fm.get("created")) or z["datetime"]
        updated_dt = parse_iso_date(fm.get("updated")) or z["datetime"]
        rel = os.path.relpath(z["path"], args.web_wiki_dir)
        group["langs"]["zh-TW"] = {
            # Fall back to the EN group id, not the zh filename: the two stems
            # can differ (M₁dG vs M1dG) and the canonical one reads better.
            "title": fm_text(fm.get("title")) or group["id"],
            "description": fm_text(fm.get("description")),
            "created": created_dt.date().isoformat(),
            "updated": updated_dt.date().isoformat(),
            "tags": fm.get("tags") or [],
            "filename": basename,
            "path": f"wiki/{urllib.parse.quote(rel.replace(os.sep, '/'))}",
        }
        if str(fm.get("starred", "")).lower() == "true":
            group["starred"] = True

    ordered = sorted(
        groups.values(),
        key=lambda g: ranks.get(g["id"], 0.0),
        reverse=True,
    )
    n_notes = len(ordered)  # before the index pseudo-entry
    # Index pseudo-entry (no markdown behind it): opened when the reader's
    # Wiki tab is clicked. Empty dates keep it out of the recency sort.
    ordered.insert(
        0,
        {
            "id": "wiki-index",
            "kind": "wiki",
            "active": True,
            "langs": {
                "en-US": {
                    "title": "[index] wiki notes",
                    "description": "Index of the most recently created/updated wiki notes.",
                    "created": "",
                    "updated": "",
                    "tags": [],
                    "path": "pages/wiki-index.html",
                },
                "zh-TW": {
                    "title": "Wiki 筆記索引",
                    "description": "最近建立／更新的 wiki 筆記索引。",
                    "created": "",
                    "updated": "",
                    "tags": [],
                    "path": "pages/wiki-index.html",
                },
            },
        },
    )
    os.makedirs(args.web_data_dir, exist_ok=True)
    out_path = os.path.join(args.web_data_dir, "wiki.json")
    payload = {
        "generated": get_timestamp(),
        "wiki": ordered,
    }
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(
        f"Wrote {out_path} ({n_notes} notes, {copied} files copied to {args.web_wiki_dir}/)"
    )


def read_env_file(path):
    """Parse simple KEY=VALUE lines from a .env file into a dict."""
    env = {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, _, value = line.partition("=")
                env[key.strip()] = value.strip().strip("\"'")
    except OSError:
        pass
    return env


def main():
    parser = argparse.ArgumentParser(
        description="Update root README.md with topic counts and document lists."
    )
    parser.add_argument(
        "--notes_dir",
        default="src/notes",
        help="Directory containing topics (default: src/notes)",
    )
    parser.add_argument(
        "--tasks_dir",
        default="src/tasks",
        help="Directory containing task outputs (default: src/tasks)",
    )
    parser.add_argument(
        "--output",
        default="README.md",
        help="Path to the output README file (default: README.md)",
    )
    parser.add_argument(
        "--web_data_dir",
        default="web/public/data",
        help="Directory for generated web data files (default: web/public/data)",
    )
    parser.add_argument(
        "--web_tasks_dir",
        default="web/public/tasks",
        help="Directory task markdown is copied to for the reader (default: web/public/tasks)",
    )
    parser.add_argument(
        "--web_wiki_dir",
        default="web/public/wiki",
        help="Directory wiki-note markdown is copied to for the reader (default: web/public/wiki)",
    )
    parser.add_argument(
        "--wiki-limit",
        type=int,
        default=WIKI_LIMIT_DEFAULT,
        help=f"Max wiki notes in the reader feed by score; notes with a zh-TW translation are always kept (default: {WIKI_LIMIT_DEFAULT})",
    )
    parser.add_argument(
        "--wiki-recent-days",
        type=int,
        default=WIKI_RECENT_DAYS_DEFAULT,
        help=f"Always include entity notes touched within N days, like the zh-TW keeper rule; 0 disables (default: {WIKI_RECENT_DAYS_DEFAULT})",
    )
    parser.add_argument(
        "--wiki-roles",
        default="web/public/data/node_roles.json",
        help="node_roles.json supplying centrality for wiki scoring",
    )
    parser.add_argument(
        "--wiki-half-life",
        type=float,
        default=WIKI_HALF_LIFE_DAYS,
        help="Recency half-life in days (default: 60)",
    )
    parser.add_argument(
        "--wiki-weights",
        type=lambda s: _parse_weights(s),
        default=WIKI_WEIGHTS_DEFAULT,
        metavar="REC,CEN,STAR,QUAL",
        help="Score weights, 4 comma-separated floats (default: 0.5,0.35,0.1,0.05)",
    )
    parser.add_argument(
        "--wiki-no-score",
        action="store_true",
        help="Skip centrality scoring; rank by recency only (old behavior)",
    )
    parser.add_argument(
        "--skip-web",
        action="store_true",
        help="Only update the README; skip emitting web/public/tasks.json and copying markdown",
    )
    parser.add_argument(
        "--skip-readme",
        action="store_true",
        help="Only refresh the reader web artifacts (tasks.json + markdown); leave README.md unchanged",
    )
    args = parser.parse_args()

    # GitHub repo/branch come from the repo .env (GITHUB_REPO_URL / GITHUB_BRANCH).
    # No hardcoded fallback — both are required to build the repo link paths, so
    # raise if either is missing. The .git suffix is stripped so the links stay
    # clean.
    file_env = read_env_file(".env")
    args.repo_url = (file_env.get("GITHUB_REPO_URL") or "").rstrip("/").removesuffix(".git")
    if not args.repo_url:
        raise RuntimeError(
            "GITHUB_REPO_URL is not set in .env — required to build README repo links."
        )
    args.branch = file_env.get("GITHUB_BRANCH") or ""
    if not args.branch:
        raise RuntimeError(
            "GITHUB_BRANCH is not set in .env — required to build README repo links."
        )

    notes_dir = args.notes_dir
    if not os.path.isdir(notes_dir):
        print(f"Notes directory not found: {notes_dir}")
        return

    # Get git repo root
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
        )
        repo_root = result.stdout.strip() if result.returncode == 0 else os.getcwd()
    except Exception:
        repo_root = os.getcwd()

    topics = sorted([
        d for d in os.listdir(notes_dir) if os.path.isdir(os.path.join(notes_dir, d))
    ])

    topic_data = []
    document_data = []

    for topic in topics:
        topic_path = os.path.join(notes_dir, topic)
        readme_path = os.path.join(topic_path, "README.md")
        if not os.path.exists(readme_path):
            index_path = os.path.join(topic_path, "index.md")
            if os.path.exists(index_path):
                readme_path = index_path

        md_files = glob.glob(os.path.join(topic_path, "*.md"))

        documents = [
            f for f in md_files if os.path.basename(f).startswith("_document_")
        ]

        # Count markdown files excluding README.md and index.md
        entity_count = sum(
            1
            for f in md_files
            if os.path.basename(f).lower() not in ["readme.md", "index.md"]
        )

        # Date the topic's notes content was last updated. Prefer the latest
        # git commit touching the topic's markdown files (so a bulk checkout
        # or a _triples.json regeneration that retouches mtimes does not skew
        # the date); fall back to filesystem mtime when git has no history
        # (e.g. a brand-new, untracked topic). Restricting to **/*.md keeps
        # derived artifacts such as _triples.json out of the calculation.
        last_updated_dt = None
        git_result = subprocess.run(
            ["git", "log", "-1", "--format=%aI", "--", f":(glob){topic_path}/**/*.md"],
            capture_output=True,
            text=True,
            cwd=repo_root,
        )
        if git_result.returncode == 0 and git_result.stdout.strip():
            try:
                last_updated_dt = datetime.fromisoformat(
                    git_result.stdout.strip()
                ).astimezone()
            except ValueError:
                last_updated_dt = None
        if last_updated_dt is None and md_files:
            last_updated_dt = max(
                datetime.fromtimestamp(os.path.getmtime(f)).astimezone()
                for f in md_files
            )

        last_updated_str = (
            last_updated_dt.strftime("%d_%b_%Y").upper() if last_updated_dt else "---"
        )

        topic_files, topic_size, topic_words = get_dir_size_and_count(topic_path)

        topic_data.append({
            "topic": topic,
            "last_updated": last_updated_str,
            "last_updated_dt": last_updated_dt
            or datetime.fromtimestamp(0).astimezone(),
            "entities": entity_count,
            "documents": len(documents),
            "words": topic_words,
            "disk_size": topic_size,
        })

        for doc in sorted(documents):
            # Get commit date from git history, fall back to filesystem mtime
            git_dt = get_git_commit_date(doc, repo_root)
            if git_dt:
                mtime_dt = git_dt.astimezone()
            else:
                mtime = os.path.getmtime(doc)
                mtime_dt = datetime.fromtimestamp(mtime).astimezone()
            mtime_str = mtime_dt.strftime("%d_%b_%Y %I:%M %p %Z").upper()

            word_count = count_words(doc)
            document_data.append({
                "topic": topic,
                "date": mtime_str,
                "datetime": mtime_dt,
                "path": doc,
                "words": word_count,
            })

    # --- Scan tasks directory for .md files (recursive) ---
    task_data = []
    tasks_dir = args.tasks_dir
    if os.path.isdir(tasks_dir):
        for dirpath, dirnames, filenames in os.walk(tasks_dir):
            dirnames[:] = [d for d in dirnames if not d.startswith(".")]
            for fname in sorted(filenames):
                if fname.endswith(".md") and not fname.startswith("."):
                    fpath = os.path.join(dirpath, fname)
                    if os.path.isfile(fpath):
                        rel_path = os.path.relpath(fpath, ".")
                        git_dt = get_git_commit_date(fpath, repo_root)
                        if git_dt:
                            mtime_dt = git_dt.astimezone()
                        else:
                            mtime_dt = datetime.fromtimestamp(
                                os.path.getmtime(fpath)
                            ).astimezone()
                        mtime_str = mtime_dt.strftime("%d_%b_%Y %I:%M %p %Z").upper()
                        word_count = count_words(fpath)
                        task_data.append({
                            "date": mtime_str,
                            "datetime": mtime_dt,
                            "path": rel_path,
                            "words": word_count,
                        })
        task_data.sort(key=lambda x: x["datetime"], reverse=True)

    # --- Emit web artifacts for the reader panel (tasks.json + md copies) ---
    if not args.skip_web:
        # Hand-maintained zh-TW translations live web-only under
        # web/public/tasks/zh-TW/; register them alongside the src/tasks scan.
        build_web_tasks(task_data + scan_web_zh_tasks(args), args)
        # Wiki feed: top --wiki-limit entity notes -> wiki.json + en-US copies.
        # zh-TW joins via web/public/wiki/zh-TW (hand-maintained, like tasks).
        build_web_wiki(scan_notes_for_web(notes_dir), args, repo_root)
        # Article card stats sidecar (articles.json stays hand-maintained).
        build_articles_stats(args)

    # Prepare new content
    new_timestamp = get_timestamp()
    total_files, total_size, total_words = get_dir_size_and_count(notes_dir)

    topics_table = [
        "| topic | updated | documents | entities | words | disk |",
        "| :--- | :--- | :---: | :---: | :---: | :---: |",
    ]
    total_entities = 0
    total_docs = 0
    for t in topic_data:
        topic_gh = f"{args.repo_url}/tree/{args.branch}/{urllib.parse.quote(notes_dir + '/' + t['topic'], safe='/')}"
        topic_obsidian = f"[[src/notes/{t['topic']}/README\\|wiki]]"
        topics_table.append(
            f"| [{t['topic']}]({topic_gh}) {topic_obsidian} | {t['last_updated']} | {t['documents']} | {t['entities']} | {format_number(t['words'])} | {format_size(t['disk_size'])} |"
        )
        total_entities += t["entities"]
        total_docs += t["documents"]
    topics_table.append("| --- | --- | ---: | ---: | ---: | ---: |")
    topics_table.append(
        f"| **subtotal** | {max(t['last_updated_dt'] for t in topic_data).strftime('%d_%b_%Y').upper()} | **{total_docs}** | **{total_entities}** | **{format_number(total_words)}** | **{format_size(total_size)}** |"
    )

    # Sort documents by date descending (newest first)
    def parse_date(date_str):
        try:
            return datetime.strptime(date_str, "%d_%b_%Y")
        except ValueError:
            return datetime.min

    document_data.sort(key=lambda x: x["datetime"], reverse=True)

    docs_list = []
    for d in document_data:
        basename = os.path.basename(d["path"])
        # Create display name by removing _document_ prefix and .md extension
        display_name = re.sub(r"^_document_\s*-\s*", "", basename)
        display_name = re.sub(r"\.md$", "", display_name)
        # Truncate to 100 characters if needed
        if len(display_name) > 100:
            display_name = display_name[:97].rstrip() + "..."
        doc_gh = f"{args.repo_url}/blob/{args.branch}/{urllib.parse.quote(d['path'], safe='/')}"
        doc_wiki = f"[[{d['path']}|wiki]]"
        docs_list.append(
            f"- `{d['topic']}`: [{display_name}]({doc_gh}) {doc_wiki} ({d['date']})"
        )

    # Build task list
    task_list_lines = []
    for t in task_data:
        basename = os.path.basename(t["path"])
        display_name = re.sub(r"\.md$", "", basename)
        if len(display_name) > 100:
            display_name = display_name[:97].rstrip() + "..."
        # Show subfolder prefix when file is not in tasks root
        rel = os.path.relpath(t["path"], tasks_dir)
        prefix = os.path.dirname(rel)
        if prefix:
            display_name = f"`{prefix}/` {display_name}"
        task_gh = f"{args.repo_url}/blob/{args.branch}/{urllib.parse.quote(t['path'], safe='/')}"
        task_wiki = f"[[{t['path']}|wiki]]"
        task_list_lines.append(
            f"- [{display_name}]({task_gh}) {task_wiki} ({t['date']})"
        )

    # Build the graph-datasets table (Combined / Triples / Wiki) from the
    # web/public/data artifacts. Counts come from the *_nodes.json /
    # *_edges.json files; build date + short hash come from version.json
    # (the content hash written by the graph rebuild pipeline).
    def _json_len(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            # edges are int-encoded as {ids, labels, edges}; nodes are a list
            if isinstance(data, dict):
                return len(data.get("edges", []))
            return len(data)
        except Exception:
            return None

    graph_meta = {}
    try:
        with open(
            os.path.join(args.web_data_dir, "version.json"), "r", encoding="utf-8"
        ) as f:
            graph_meta = json.load(f)
    except Exception:
        pass
    build_hash = graph_meta.get("hash") or ""
    build_dt = None
    if graph_meta.get("generated"):
        try:
            build_dt = datetime.strptime(str(graph_meta["generated"])[:10], "%Y-%m-%d")
        except ValueError:
            build_dt = None
    build_str = build_dt.strftime("%d_%b_%Y").upper() if build_dt else "---"

    dataset_rows = [
        (
            "**Combined** *(default)*",
            "nodes.json, edges.json, edge-context-*.json, legend.json, graph-meta.json, node_roles.json, roles-meta.json",
            "nodes.json",
            "edges.json",
        ),
        ("**Triples**", "triples-*.json", "triples-nodes.json", "triples-edges.json"),
        ("**Wiki**", "wiki-*.json", "wiki-nodes.json", "wiki-edges.json"),
    ]
    datasets_table = [
        "| Dataset | `web/public/data/` files | Nodes | Edges |",
        "| :--- | :--- | ---: | ---: |",
    ]
    counts = {}
    for name, files, nodes_f, edges_f in dataset_rows:
        n = _json_len(os.path.join(args.web_data_dir, nodes_f))
        e = _json_len(os.path.join(args.web_data_dir, edges_f))
        counts[nodes_f] = n
        datasets_table.append(
            f"| {name} | `{files}` | "
            f"{format_number(n) if n is not None else '---'} | "
            f"{format_number(e) if e is not None else '---'} |"
        )

    # Overlap stats for the merge note (shared ids / edge pairs across the
    # triples and wiki sources that the combined build deduplicates).
    def _json_ids(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return {x.get("id") for x in json.load(f)}
        except Exception:
            return None

    def _json_pairs(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                edges = decode_edges(json.load(f))
            return {(e.get("from"), e.get("to")) for e in edges}
        except Exception:
            return None

    t_ids = _json_ids(os.path.join(args.web_data_dir, "triples-nodes.json"))
    w_ids = _json_ids(os.path.join(args.web_data_dir, "wiki-nodes.json"))
    shared_nodes = len(t_ids & w_ids) if t_ids and w_ids else None
    t_pairs = _json_pairs(os.path.join(args.web_data_dir, "triples-edges.json"))
    w_pairs = _json_pairs(os.path.join(args.web_data_dir, "wiki-edges.json"))
    both_edges = len(t_pairs & w_pairs) if t_pairs and w_pairs else None

    if shared_nodes is not None and both_edges is not None:
        overlap_body = (
            f"{format_number(shared_nodes)} entities appear in both sources "
            f"({format_number(len(t_ids))} triples + {format_number(len(w_ids))} wiki "
            f"− {format_number(shared_nodes)} shared → {format_number(counts['nodes.json'])}); "
            f"edges are unioned by (`from`, `to`) pair — "
            f"{format_number(both_edges)} edge pairs are shared, and an edge present "
            "in both graphs is emitted once with both sources recorded."
        )
    else:
        overlap_body = "Overlap stats unavailable (missing source files)."

    # GitHub-flavored alert/callout: the `[!NOTE]` marker must sit alone on the
    # first blockquote line (no custom title — GitHub only supports the five
    # alert types), and every continuation line must carry the leading `>`.
    # Obsidian renders this same block as a titled callout.
    graph_datasets_content = (
        "> [!NOTE]\n>\n> **Combined Merge**\n>\n"
        + "> The combined dataset is the union of the triples and wiki graphs, "
        + "deduplicated by canonical id (`norm(label)`). "
        + overlap_body
        + "\n\n"
        + "\n".join(datasets_table)
        + f"\n\nBuild: {build_str} · hash `{build_hash or '---'}`"
    )

    # Build marker-delimited sections. Section headings live outside the
    # generated markers (authored in the README, like the graph-datasets
    # heading) so they can be reworded without being clobbered on regeneration.
    summary_table_content = "\n".join(topics_table)
    doc_list_content = (
        "## Documents\n\n"
        "<details>\n"
        f"<summary><strong>Documents ({len(document_data)} total)</strong> — click to expand</summary>\n\n"
        + "\n".join(docs_list)
        + "\n\n</details>"
    )
    task_list_content = (
        "## Tasks\n\n"
        "<details>\n"
        f"<summary><strong>Tasks ({len(task_data)} total)</strong> — click to expand</summary>\n\n"
        + "\n".join(task_list_lines)
        + "\n\n</details>"
    )

    sections = {
        "summary_table": summary_table_content,
        "document_list": doc_list_content,
        "task_list": task_list_content,
        "graph_datasets": graph_datasets_content,
    }

    # Headings authored outside the generated markers; only emitted when
    # bootstrapping a brand-new README (existing READMEs keep their own).
    section_headings = {
        "summary_table": "## Summary Table",
    }

    if args.skip_readme:
        print(
            "Reader web artifacts refreshed (tasks); README left "
            "unchanged (--skip-readme)."
        )
        return

    # Read existing README if present
    if os.path.exists(args.output):
        with open(args.output, "r", encoding="utf-8") as f:
            existing = f.read()
    else:
        existing = ""

    if not existing or not has_markers(existing):
        # Fresh build (first run or pre-marker README)
        final = "# llm-wiki-jk\n\n"
        for name, content in sections.items():
            heading = section_headings.get(name)
            if heading:
                final += heading + "\n\n"
            final += make_marker_block(name, content) + "\n\n"
    else:
        # Update markers in-place, preserving everything else
        final = existing
        for name, content in sections.items():
            final = update_section(final, name, content)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(final.rstrip() + "\n")

    print(f"Successfully updated {args.output} at {new_timestamp}")


if __name__ == "__main__":
    main()
