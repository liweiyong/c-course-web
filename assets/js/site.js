/* ============================================================================
   《C程序设计》课程教学网站 · 站点脚本
   三件事，都很轻：
     1) 给每个代码块加一个"复制"按钮（纯图标，不产生文字，不影响选中复制）
     2) 课程目录页的关键词筛选（不提交表单，纯前端过滤）
     3) 章节页"回到顶部"锚点（若页面底部提供了 #siteTop）
   ★ 全站不使用动画：这里只做 DOM 操作与类名切换，没有任何计时器动画。
   ========================================================================== */
(function () {
  'use strict';

  /* ------------------------------------------------------------ 1. 代码复制 */
  var ICON =
    '<svg viewBox="0 0 16 16" width="13" height="13" aria-hidden="true" focusable="false">' +
    '<path d="M5.5 2.5h5A1.5 1.5 0 0 1 12 4v5a1.5 1.5 0 0 1-1.5 1.5h-5A1.5 1.5 0 0 1 4 9V4a1.5 1.5 0 0 1 1.5-1.5z" ' +
    'fill="none" stroke="currentColor" stroke-width="1.3"/>' +
    '<path d="M3.6 10.6h-.6A1.5 1.5 0 0 1 1.5 9.1V3.6A1.5 1.5 0 0 1 3 2.1h5.5A1.5 1.5 0 0 1 10 3.6v.5" ' +
    'fill="none" stroke="currentColor" stroke-width="1.3"/></svg>';

  /* 取"纯代码"文本：克隆后去掉复制按钮本身，避免把按钮文字带进剪贴板 */
  function codeOf(pre) {
    var clone = pre.cloneNode(true);
    var btn = clone.querySelector('.code-copy');
    if (btn && btn.parentNode) { btn.parentNode.removeChild(btn); }
    return clone.textContent.replace(/\u00a0/g, ' ');
  }

  function flash(btn, ok) {
    btn.className = 'code-copy ' + (ok ? 'is-done' : 'is-fail');
    btn.title = ok ? '已复制到剪贴板' : '复制失败，请手动选择代码';
    window.setTimeout(function () {
      btn.className = 'code-copy';
      btn.title = '复制代码';
    }, 1500);
  }

  function copyByTextarea(text, btn) {
    var ok = false;
    try {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', 'readonly');
      ta.style.position = 'fixed';
      ta.style.top = '-1000px';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      ok = document.execCommand('copy');
      document.body.removeChild(ta);
    } catch (e) { ok = false; }
    flash(btn, ok);
  }

  function copyCode(pre, btn) {
    var text = codeOf(pre);
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () {
        flash(btn, true);
      }, function () {
        copyByTextarea(text, btn);
      });
    } else {
      copyByTextarea(text, btn);
    }
  }

  function addCopyButtons() {
    var pres = document.querySelectorAll('pre.code');
    Array.prototype.forEach.call(pres, function (pre) {
      if (pre.querySelector('.code-copy')) { return; }
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'code-copy';
      btn.title = '复制代码';
      btn.setAttribute('aria-label', '复制代码');
      btn.innerHTML = ICON;
      btn.addEventListener('click', function () { copyCode(pre, btn); });
      pre.appendChild(btn);
    });
  }

  /* ------------------------------------------------------------ 2. 目录筛选 */
  function initFilter() {
    var inp = document.getElementById('siteFilter');
    if (!inp) { return; }
    var rows = Array.prototype.slice.call(document.querySelectorAll('tr[data-text]'));
    var mods = Array.prototype.slice.call(document.querySelectorAll('[data-modblock]'));
    var parts = Array.prototype.slice.call(document.querySelectorAll('[data-partblock]'));
    var cnt = document.getElementById('siteFilterCount');
    var empty = document.getElementById('siteFilterEmpty');

    function visible(el) { return el.style.display !== 'none'; }

    function run() {
      var q = (inp.value || '').trim().toLowerCase();
      var hit = 0;
      rows.forEach(function (tr) {
        var hay = (tr.getAttribute('data-text') || '').toLowerCase();
        var ok = !q || hay.indexOf(q) >= 0;
        tr.style.display = ok ? '' : 'none';
        if (ok) { hit++; }
      });
      mods.forEach(function (m) {
        var any = Array.prototype.slice.call(m.querySelectorAll('tr[data-text]')).some(visible);
        m.style.display = any ? '' : 'none';
      });
      parts.forEach(function (p) {
        var any = Array.prototype.slice.call(p.querySelectorAll('tr[data-text]')).some(visible);
        p.style.display = any ? '' : 'none';
      });
      if (cnt) {
        cnt.textContent = q ? ('筛选结果：' + hit + ' 章 / 共 ' + rows.length + ' 章')
                            : ('共 ' + rows.length + ' 章 · 点击"进入"打开章节页');
      }
      if (empty) { empty.style.display = hit ? 'none' : ''; }
    }

    inp.addEventListener('input', run);
    inp.addEventListener('search', run);
    inp.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { inp.value = ''; run(); }
    });
    run();
  }

  function init() {
    addCopyButtons();
    initFilter();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
