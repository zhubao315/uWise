#!/usr/bin/env python3
"""Build a static Knowledge Explorer and a content-quality dashboard.

Reads the generated encyclopedia index plus the local vault export, and writes:
  docs/uwise-search-index.json       compact client-side search data
  docs/generated/knowledge-explorer.md
  docs/generated/uwise-quality.md
No external services, no fabricated metrics. Safe to run after each sync.
"""

from __future__ import annotations

import collections
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(os.environ.get("UWISE_DIR", ".")).resolve()
VAULT_DIR = Path(os.environ.get("VAULT_DIR", "/tmp/uwise-vault-shadow"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.publish_governance import parse_frontmatter  # noqa: E402

INDEX = ROOT / "docs/uwise-encyclopedia-index.json"
SEARCH_INDEX = ROOT / "docs/uwise-search-index.json"
PAGES = ROOT / "docs/generated"


def clean_excerpt(text: str) -> str:
    """Build a short, plain-text excerpt for search results."""
    lines = []
    for line in text.splitlines():
        s = line.strip().lstrip(">").strip()
        if not s or s.startswith("#") or s.startswith("---"):
            continue
        if '<span class="uw-unresolved"' in s:
            s = re.sub(r"<[^>]+>", "", s)
        s = re.sub(r"[*_`\[\]]", "", s)
        if len(s) > 12:
            lines.append(s)
        if sum(len(x) for x in lines) > 130:
            break
    return " ".join(lines)[:240]


def load_extras() -> dict[str, dict[str, Any]]:
    """Collect aliases, tags and excerpts keyed by stable source id."""
    extras: dict[str, dict[str, Any]] = {}
    if not VAULT_DIR.exists():
        return extras
    for path in VAULT_DIR.rglob("*.md"):
        rel = path.relative_to(VAULT_DIR).as_posix()
        sid = "e-" + hashlib.sha1(rel.encode("utf8")).hexdigest()[:12]
        text = path.read_text(encoding="utf8", errors="replace")
        try:
            fm, body = parse_frontmatter(text)
        except Exception:  # noqa: BLE001
            fm, body = {}, text
        aliases = fm.get("aliases") or []
        tags = fm.get("tags") or []
        if not isinstance(aliases, list):
            aliases = [str(aliases)]
        if not isinstance(tags, list):
            tags = [str(tags)]
        extras[sid] = {
            "aliases": [str(a) for a in aliases][:8],
            "tags": [str(t) for t in tags][:10],
            "excerpt": clean_excerpt(body),
        }
    return extras


def main() -> None:
    """Generate the Explorer data, explorer page and quality dashboard."""
    data = json.loads(INDEX.read_text(encoding="utf8"))
    entries: list[dict[str, Any]] = data["entries"]
    extras = load_extras()
    search = []
    for e in entries:
        extra = extras.get(e["source_id"], {})
        search.append(
            {
                "slug": e["slug"],
                "title": e["title"],
                "category": e["category"],
                "status": e["status"],
                "quality": e["quality"],
                "summary": extra.get("excerpt", ""),
                "aliases": extra.get("aliases", []),
                "tags": extra.get("tags", []),
            }
        )
    SEARCH_INDEX.write_text(
        json.dumps({"count": len(search), "entries": search}, ensure_ascii=False) + "\n",
        encoding="utf8",
    )

    PAGES.mkdir(parents=True, exist_ok=True)
    explorer = """---
title: Knowledge Explorer
description: 静态知识检索中心 · 搜索标题、别名、摘要与标签，按分类和状态筛选
---

# Knowledge Explorer

> 纯静态检索：数据来自 `/uWise/uwise-search-index.json`，不依赖后端。支持标题/别名/摘要检索、分类与状态筛选、分页和可分享的 URL 参数。

<div class="ke-controls">
  <input id="ke-search" type="search" placeholder="搜索概念、方法、别名、标签…" autocomplete="off" />
  <select id="ke-category"><option value="">全部主题</option></select>
  <select id="ke-status"><option value="">全部状态</option></select>
  <select id="ke-quality"><option value="">全部质量</option></select>
  <span id="ke-count"></span>
</div>

<div id="ke-results"></div>
<nav id="ke-pager"></nav>

<script>
(function () {
  function init() {
    var box = document.getElementById('ke-search');
    if (!box || box.dataset.ready) return;
    box.dataset.ready = '1';
    var cat = document.getElementById('ke-category');
    var sta = document.getElementById('ke-status');
    var qua = document.getElementById('ke-quality');
    var out = document.getElementById('ke-results');
    var pager = document.getElementById('ke-pager');
    var countEl = document.getElementById('ke-count');
    var data = [], page = 1, size = 20;

    function esc(s) {
      return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
        return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];
      });
    }
    function highlight(text, q) {
      var t = esc(text);
      if (!q) return t;
      try {
        return t.replace(new RegExp('(' + q.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&') + ')', 'gi'),
          '<mark>$1</mark>');
      } catch (e) { return t; }
    }
    function options(select, values) {
      values.forEach(function (v) {
        var o = document.createElement('option'); o.value = v; o.textContent = v; select.appendChild(o);
      });
    }
    function syncUrl() {
      var p = new URLSearchParams();
      var q = box.value.trim(); if (q) p.set('q', q);
      if (cat.value) p.set('category', cat.value);
      if (sta.value) p.set('status', sta.value);
      if (qua.value) p.set('quality', qua.value);
      if (page > 1) p.set('page', String(page));
      history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : ''));
    }
    function render() {
      var q = box.value.trim().toLowerCase();
      var rows = data.filter(function (e) {
        if (cat.value && e.category !== cat.value) return false;
        if (sta.value && e.status !== sta.value) return false;
        if (qua.value && e.quality !== qua.value) return false;
        if (!q) return true;
        return [e.title, e.summary, e.category].concat(e.aliases || [], e.tags || [])
          .join(' ').toLowerCase().indexOf(q) >= 0;
      });
      var pages = Math.max(1, Math.ceil(rows.length / size));
      page = Math.min(page, pages);
      var slice = rows.slice((page - 1) * size, page * size);
      countEl.textContent = rows.length + ' 条结果 · 第 ' + page + '/' + pages + ' 页';
      out.innerHTML = slice.map(function (e) {
        return '<article class="ke-item"><h3><a href="/uWise/vault-encyclopedia/' +
          esc(e.slug) + '/">' + highlight(e.title, q) + '</a></h3>' +
          '<p>' + highlight(e.summary || '（暂无摘要）', q) + '</p>' +
          '<small>' + esc(e.category) + ' · ' + esc(e.status) + ' · ' + esc(e.quality) + '</small></article>';
      }).join('') || '<p>没有匹配的词条。试试更短的关键词。</p>';
      pager.innerHTML = '';
      [['上一页', page - 1], ['下一页', page + 1]].forEach(function (pair) {
        var b = document.createElement('button');
        b.textContent = pair[0];
        b.disabled = pair[1] < 1 || pair[1] > pages;
        b.onclick = function () { page = pair[1]; syncUrl(); render(); window.scrollTo(0, 0); };
        pager.appendChild(b);
      });
    }
    [box, cat, sta, qua].forEach(function (el) {
      el.addEventListener('input', function () { page = 1; syncUrl(); render(); });
    });
    document.addEventListener('keydown', function (ev) {
      if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === 'k') { ev.preventDefault(); box.focus(); }
    });
    fetch('/uWise/uwise-search-index.json').then(function (r) { return r.json(); }).then(function (d) {
      data = d.entries || [];
      options(cat, Array.from(new Set(data.map(function (e) { return e.category; }))).sort());
      options(sta, Array.from(new Set(data.map(function (e) { return e.status; }))).sort());
      options(qua, Array.from(new Set(data.map(function (e) { return e.quality; }))).sort());
      var p = new URLSearchParams(location.search);
      box.value = p.get('q') || ''; cat.value = p.get('category') || '';
      sta.value = p.get('status') || ''; qua.value = p.get('quality') || '';
      page = parseInt(p.get('page') || '1', 10) || 1;
      render();
    }).catch(function () { out.textContent = '检索索引加载失败，请稍后重试。'; });
  }
  if (window.document$ && typeof window.document$.subscribe === 'function') window.document$.subscribe(init);
  else if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
</script>
"""
    (PAGES / "knowledge-explorer.md").write_text(explorer, encoding="utf8")

    by_status = collections.Counter(e["status"] for e in entries)
    by_quality = collections.Counter(e["quality"] for e in entries)
    by_category = collections.Counter(e["category"] for e in entries)
    broken = sum(e["broken_links"] for e in entries)
    curated = [
        e
        for e in entries
        if e["status"] in ("active", "published")
        and e["quality"] == "synced"
        and e["broken_links"] == 0
    ]
    curated_lines = (
        "\n".join(
            f'- [{e["title"]}](/uWise/vault-encyclopedia/{e["slug"]}/) · {e["category"]}'
            for e in sorted(curated, key=lambda x: x["title"])[:40]
        )
        or "- _暂无符合条件的条目_"
    )
    quality = f"""---
title: 内容质量仪表盘
description: 基于生成索引的确定性质量信号 · 不代表事实核验
---

# 内容质量仪表盘

> 所有数字来自 `uwise-encyclopedia-index.json`，是机器可核验信号；**不等于人工审核或事实正确性**。

## 总体分布

| 维度 | 分布 |
|---|---|
| 状态 | {by_status.most_common(8)} |
| 质量标记 | {by_quality.most_common()} |
| 分类（前 8） | {by_category.most_common(8)} |
| 未解析双链 | {broken} 个引用，涉及 {sum(1 for e in entries if e['broken_links'])} 篇 |
| 可进入精选池 | {len(curated)} 篇（状态 active/published、质量 synced、无断链） |

## 精选知识（确定性筛选，前 40）

{curated_lines}

## 说明

- `stub` 仅表示正文很短；短定义不等于低价值，`synced` 也不等于经过核验。
- `draft` / `unreviewed` 条目仍公开显示，但不应被当作正式知识引用。
- 断链详情见[未解析双链报告](uwise-broken-links.md)，审核口径见[审核结论](uwise-review-summary.md)。
"""
    (PAGES / "uwise-quality.md").write_text(quality, encoding="utf8")
    print(f"[explorer] index={len(search)} curated={len(curated)}")


if __name__ == "__main__":
    main()
