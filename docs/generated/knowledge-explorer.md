---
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
        return t.replace(new RegExp('(' + q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi'),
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
