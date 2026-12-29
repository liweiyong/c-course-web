# -*- coding: utf-8 -*-
"""《C程序设计》课程教学网站构建器（幂等，可重复执行）。

由 content_data.py 的 12 章 8 段式内容生成：
  3 门户页 + 12 章节页 + 3 配套文档页 + site-data.json + README.md
所有样式、脚本与页面均零动画、零第三方库，可直接离线打开或托管到 GitHub Pages。
"""
import os, re, json, sys
from html import escape

sys.stdout.reconfigure(encoding='utf-8')
DST = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DST)
from content_data import COURSE, CHAPTERS
try:
    from content_expand import EXPAND
except ImportError:
    EXPAND = {}

TYPES = set("char short int long float double void signed unsigned struct union enum _Bool const static extern auto register volatile".split())
KEYWORDS = set("if else for while do switch case default break continue return sizeof typedef goto".split())
TOKEN = re.compile(
    r'(/\*[\s\S]*?\*/|//[^\n]*)'
    r'|("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')'
    r'|(^[ \t]*#[ \t]*[a-zA-Z_]+)'
    r'|(\b\d+(?:\.\d+)?[fFlLuU]*\b)'
    r'|(\b[A-Za-z_]\w*\b)', re.M)


def highlight_c(src):
    out, last = [], 0
    for m in TOKEN.finditer(src):
        out.append(escape(src[last:m.start()]))
        s = m.group(0)
        if m.group(1):
            out.append('<span class="cmt">%s</span>' % escape(s))
        elif m.group(2):
            out.append('<span class="str">%s</span>' % escape(s))
        elif m.group(3):
            out.append('<span class="kw">%s</span>' % escape(s))
        elif m.group(4):
            out.append('<span class="num">%s</span>' % escape(s))
        else:
            nxt = src[m.end():].lstrip()
            if s in KEYWORDS:
                cls = 'kw'
            elif s in TYPES:
                cls = 'typ'
            elif nxt.startswith('('):
                cls = 'fn'
            else:
                cls = ''
            out.append('<span class="%s">%s</span>' % (cls, escape(s)) if cls else escape(s))
        last = m.end()
    out.append(escape(src[last:]))
    return ''.join(out)


def code_block(cap, src):
    return ('<div class="codecap">%s</div><pre class="code"><code>%s</code></pre>'
            % (escape(cap), highlight_c(src.strip())))


def header(active, title):
    nav = [("index.html", "首页"), ("chapters.html", "课程目录"), ("resources.html", "配套资源"),
           ("companion/learn-outline.html", "学习提纲"), ("companion/tasks.html", "学习任务卡"),
           ("companion/appendix.html", "附件册")]
    pre = '../' if active.startswith('companion/') or active.startswith('chapters/') else ''
    links = ''.join('<a href="%s%s"%s>%s</a>' % (pre, u,
                    ' class="on"' if (active == u or (active.startswith('chapters/') and u == 'chapters.html')) else '', t)
                    for u, t in nav)
    return ('<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="UTF-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            '<title>%s</title>\n<link rel="stylesheet" href="%sassets/css/site.css">\n'
            '<script src="%sassets/js/site.js" defer></script>\n</head>\n<body>\n'
            '<div class="site-header"><div class="si">'
            '<a class="site-brand" href="%sindex.html"><span class="site-brand-mark">C</span>'
            '<span class="site-brand-txt"><b>C程序设计</b><i>%s</i></span></a>'
            '<nav class="site-nav">%s</nav></div></div>'
            % (escape(title), pre, pre, pre, escape(COURSE['subtitle']), links))


def crumb(parts, sub=False):
    pre = '../' if sub else ''
    items = []
    for i, (label, url) in enumerate(parts):
        if url:
            items.append('<a href="%s%s">%s</a>' % (pre, url, escape(label)))
        else:
            items.append('<b>%s</b>' % escape(label))
        if i < len(parts) - 1:
            items.append('<span class="sep">›</span>')
    return '<div class="site-crumb"><div class="si">%s</div></div>' % ''.join(items)


def footer(sub=False):
    pre = '../' if sub else ''
    return ('<footer class="site-footer"><div class="si">'
            '<p><b>《C程序设计》课程教学网站</b>　·　高职计算机类专业 · 零基础适用 · '
            '%d 学时 · %d 个教学模块 · %d 章 · %d 个实训任务 · 8 段式统一体例</p>'
            '<p>技术底座：Dev-C++ / VS Code + MinGW-w64（GCC 13.x）· C11 标准 · GDB 断点调试　｜　'
            '贯穿项目：%s</p>'
            '<p>双 AI 教学：Qoder CN（编码辅助）＋ DeepSeek（智能答疑）　｜　'
            '教学流程：学习目标 / 需求工单 / 知识储备 / 知识地图 / 实训任务与验收 / '
            '高频报错与调试 / 习题与 AI 助学 / 本章小结</p>'
            '<p><a href="%sindex.html">首页</a> · <a href="%schapters.html">课程目录</a> · '
            '<a href="%sresources.html">配套资源</a> · <a href="%sREADME.md">使用说明</a></p>'
            '<p class="fl">南京信息职业技术学院 <b>李维勇</b> 版权所有　邮箱：liwy@njcit.cn　2026年12月。'
            '　·　材料含 AIGC 生成内容，仅用于教学。　·　全站零动画、零第三方库，'
            '建议浏览器：Chrome / Edge / Safari 最新版。</p>'
            '</div></footer>\n</body>\n</html>\n'
            % (COURSE['hours'], len(COURSE['modules']), COURSE['chapters'], COURSE['tasks'],
               escape(COURSE['project']), pre, pre, pre, pre))


def pager(n):
    prev = ('<a href="ch%02d.html">← 上一章：%s</a>' % (n - 1, escape(CHAPTERS[n - 2]['title']))) if n > 1 else '<span class="ph"></span>'
    nxt = ('<a href="ch%02d.html">下一章：%s →</a>' % (n + 1, escape(CHAPTERS[n]['title']))) if n < len(CHAPTERS) else '<span class="ph"></span>'
    return ('<div class="site-pager"><div class="si">%s<span class="mid">第 %d / %d 章</span>%s</div></div>'
            % (prev, n, len(CHAPTERS), nxt))


def write(path, text):
    full = os.path.join(DST, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)


def build_index():
    """按已上线《Java程序设计》现代简约风格重构首页，数据全部来自 content_data.py。"""
    tpl = open(os.path.join(DST, 'home_template.html'), encoding='utf-8').read()
    assert COURSE['chapters'] == 12 and COURSE['hours'] == 72 and COURSE['tasks'] == 26

    stage_def = [
        ('stage1', '基础阶段', 'basic', [1, 2, 3]),
        ('stage2', '构造与模块化', 'basic', [4, 5]),
        ('stage3', '内存与持久化', 'advanced', [6, 7]),
        ('stage4', '综合实战', 'project', [8]),
    ]
    mod_stage = {}
    for key, label, color, idxs in stage_def:
        for m in COURSE['modules']:
            if m['idx'] in idxs:
                for n in m['chapters']:
                    mod_stage[n] = (key, label, color)

    tabs = ['<button class="tab active" role="tab" aria-selected="true" data-filter="all">全部</button>']
    for key, label, color, idxs in stage_def:
        tabs.append('<button class="tab" role="tab" aria-selected="false" data-filter="%s">%s</button>' % (key, label))

    cards = []
    for i, c in enumerate(CHAPTERS):
        key, label, color = mod_stage[c['n']]
        desc = c['summary']
        if len(desc) > 46:
            desc = desc[:46] + '…'
        cards.append(
            '<a class="chapter-card" href="chapters/ch%02d.html" data-group="%s" '
            'style="display:block;text-decoration:none;color:inherit;animation-delay:%dms">'
            '<div class="chapter-top">'
            '<span class="chapter-no">CHAPTER %02d</span>'
            '<span class="chapter-tag %s">%s</span></div>'
            '<h3>%s</h3><p class="chapter-desc">%s</p>'
            '<div class="chapter-meta">'
            '<span><svg><use href="#i-clock"/></svg>%d 课时</span>'
            '<span><svg><use href="#i-book"/></svg>%d 个任务</span>'
            '<span class="chapter-play"><svg><use href="#i-play"/></svg></span></div>'
            '<div class="chapter-progress"><i style="width:0%%"></i></div></a>'
            % (c['n'], key, i * 25, c['n'], color, label, escape(c['title']),
               escape(desc), c['hours'], c['tasks'])
        )

    html = tpl.replace('@@TABS@@', ''.join(tabs)).replace('@@CHAPTERS@@', ''.join(cards))
    write('index.html', html)
    print('built index.html (Java-style modern hero)')


def build_chapters_index():
    rows, blocks = [], []
    for m in COURSE['modules']:
        part_rows = []
        for n in m['chapters']:
            c = CHAPTERS[n - 1]
            kp = len(c['knowledge']) + len(EXPAND.get(n, {}).get('sections', []))
            hay = '第 %d 章 %s %s' % (n, c['title'], m['name'])
            part_rows.append(
                '<tr data-text="%s"><td class="c">%02d</td><td><a href="chapters/ch%02d.html">%s</a></td>'
                '<td class="n">%d 学时</td><td class="n">%d 个任务</td><td class="n">%d 节</td>'
                '<td class="c"><a class="go" href="chapters/ch%02d.html">进入</a></td></tr>'
                % (escape(hay), n, n, escape(c['title']), c['hours'], c['tasks'], kp, n))
        blocks.append('<div data-modblock><h3 class="site-modtitle">%s<span>%d 章 · %d 学时 · %d 个任务</span></h3>'
                      '<table class="site-tbl"><thead><tr><th class="c">章</th><th>章节名称</th>'
                      '<th class="c">学时</th><th class="c">任务</th><th class="c">知识节</th>'
                      '<th class="c">入口</th></tr></thead><tbody>%s</tbody></table></div>'
                      % (escape(m['name']), len(m['chapters']), m['hours'], m['tasks'], ''.join(part_rows)))
        rows.extend(part_rows)
    html = (header('chapters.html', '课程目录（%d 章）·《C程序设计》' % COURSE['chapters'])
            + crumb([('首页', 'index.html'), ('课程目录', None)])
            + '<main class="site-wrap"><div class="site-title"><h1>课程目录</h1>'
            '<p class="lead">全书 <b>%d 章 / %d 学时 / %d 个实训任务</b>，分 <b>%d 个教学模块</b>。'
            '每章一行，点「进入」打开章节页；输入框可按章号、章名或模块名实时筛选。</p>'
            '<div class="site-chips"><span class="site-chip b">C11 · GCC</span>'
            '<span class="site-chip g">8 段式统一体例</span>'
            '<span class="site-chip o">贯穿项目：%s</span></div></div>'
            % (COURSE['chapters'], COURSE['hours'], COURSE['tasks'], len(COURSE['modules']), escape(COURSE['project']))
            + '<div class="site-toolbar"><label for="siteFilter">按关键词筛选：</label>'
            + '<input id="siteFilter" type="search" placeholder="如：指针 / 数组 / 第 9 章 / 模块六" autocomplete="off">'
            + '<span class="cnt" id="siteFilterCount"></span></div>'
            + '<div id="siteFilterEmpty" style="display:none;background:#fff;border:1px solid #e2e6ec;'
            + 'border-radius:10px;padding:14px 16px;margin:-6px 0 16px;color:#8a94a3;font-size:13px;">'
            + '没有匹配的章节，请换一个关键词。</div>'
            + ''.join(blocks) + '</main>' + footer())
    write('chapters.html', html)
    print('built chapters.html')


def build_resources():
    docs = [('学习提纲', 'companion/learn-outline.html', '分阶段学习路线、建议投入与阶段验收'),
            ('学习任务卡', 'companion/tasks.html', '%d 张学习者认领 · 自学通关任务卡' % COURSE['tasks']),
            ('附件册', 'companion/appendix.html', 'ASCII 表、运算符优先级、标准库函数、常见报错与调试命令'),
            ('课程目录', 'chapters.html', '按模块筛选 %d 章正文入口' % COURSE['chapters'])]
    doc_rows = ''.join('<tr><td><a href="%s">%s</a></td><td>%s</td><td class="c"><a class="go" href="%s">打开</a></td></tr>'
                       % (u, escape(t), escape(d), u) for t, u, d in docs)
    key_data = [('站点名称', '《C程序设计》课程教学网站'), ('教学模块', '%d 个' % len(COURSE['modules'])),
                ('章节 / 学时 / 任务', '%d 章 · %d 学时 · %d 个实训任务' % (COURSE['chapters'], COURSE['hours'], COURSE['tasks'])),
                ('贯穿项目', COURSE['project']), ('编译环境', COURSE['compiler']), ('IDE 约定', COURSE['ide']),
                ('AI 分工', COURSE['ai']), ('生成方式', 'tools_build_site.py（幂等可重复构建）')]
    kv = ''.join('<tr><th>%s</th><td>%s</td></tr>' % (escape(k), escape(v)) for k, v in key_data)
    html = (header('resources.html', '配套资源 ·《C程序设计》')
            + crumb([('首页', 'index.html'), ('配套资源', None)])
            + '<main class="site-wrap"><div class="site-title"><h1>配套资源</h1>'
            + '<p class="lead">教学文档、关键数据与合规说明集中在此页，所有链接均指向站内静态文件，可离线打开。</p></div>'
            + '<section class="site-sec"><h2><span class="no">1</span>教学文档</h2>'
            + '<table class="site-tbl"><thead><tr><th>文档</th><th>说明</th><th class="c">入口</th></tr></thead>'
            + '<tbody>%s</tbody></table></section>' % doc_rows
            + '<section class="site-sec"><h2><span class="no">2</span>代码与工程约定</h2><p>'
            + '各章示例代码均内嵌在章节页的 <code>pre.code</code> 代码块中，可直接一键复制保存为 <code>.c</code> 文件；'
            + '第 8 章与第 12 章给出多文件工程与头文件组织方式。统一编译命令：</p>'
            + code_block('编译示例（开启 C11 与常用警告）', 'gcc -std=c11 -Wall -g main.c -o main.exe')
            + '<p class="note">课程不依赖第三方库；stdio.h、stdlib.h、string.h、math.h 均属 C 标准库。</p></section>'
            + '<section class="site-sec"><h2><span class="no">3</span>关键数据</h2>'
            + '<table class="site-tbl"><tbody>%s</tbody></table></section>' % kv
            + '<section class="site-sec"><h2><span class="no">4</span>合规与使用说明</h2>'
            + '<p>本站点正文为面向教学的新编内容，配合双 AI 工具使用；对外发布前请按学校与出版社规范复核。'
            + '全站零动画、零第三方库，所有资源保存在本地目录，可直接复制到任意静态托管服务。</p></section>'
            + '</main>' + footer())
    write('resources.html', html)
    print('built resources.html')


def render_table(t):
    cap = ('<div class="site-cap">%s</div>' % escape(t['cap'])) if t.get('cap') else ''
    head = ''.join('<th>%s</th>' % escape(h) for h in t['head'])
    rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % escape(str(x)) for x in r) for r in t['rows'])
    return (cap + '<div class="site-table-wrap"><table class="site-tbl"><thead><tr>%s</tr></thead>'
            '<tbody>%s</tbody></table></div>' % (head, rows))


def render_tip(tip):
    if tip.get('items'):
        body = '<ul>%s</ul>' % ''.join('<li>%s</li>' % escape(x) for x in tip['items'])
    else:
        body = ''.join('<p>%s</p>' % escape(x) for x in tip.get('p', []))
    return '<div class="site-tip %s"><b>%s</b>%s</div>' % (tip.get('type', 'note'), escape(tip['title']), body)


def render_faq(items):
    if not items:
        return ''
    return ('<div class="site-faq"><b>初学者常见疑问</b>%s</div>'
            % ''.join('<details><summary>%s</summary><div class="ans">%s</div></details>'
                      % (escape(q), ''.join('<p>%s</p>' % escape(a) for a in (ans if isinstance(ans, list) else [ans])))
                      for q, ans in items))


def render_knowledge(k):
    full = k['h']
    m = re.match(r'^(\d+\.\d+)\s*(.*)$', full)
    num, title = (m.group(1), m.group(2)) if m else ('', full)
    body = ''.join('<p>%s</p>' % escape(p) for p in k.get('p', []))
    if 'code' in k:
        body += code_block(k['code']['cap'], k['code']['src'])
    for cd in k.get('codes', []):
        body += code_block(cd['cap'], cd['src'])
    if 'table' in k:
        body += render_table(k['table'])
    if 'tip' in k:
        body += render_tip(k['tip'])
    if 'faq' in k:
        body += render_faq(k['faq'])
    return '<div class="site-kp"><h3><span class="kn">%s</span>%s</h3>%s</div>' % (
        escape(num), escape(title), body)


def build_chapter(c):
    n = c['n']
    ex_data = EXPAND.get(n, {})
    m = next(x for x in COURSE['modules'] if x['idx'] == c['module'])
    knowledge = list(c['knowledge']) + list(ex_data.get('sections', []))
    goals = {g: list(c['goals'][g]) + list(ex_data.get('goals_extra', {}).get(g, []))
             for g in ('知识', '能力', '素养')}
    map_items = list(c['map']) + list(ex_data.get('map_extra', []))
    errors = list(c['errors']) + list(ex_data.get('errors_extra', []))
    ai_list = list(c['ai']) + list(ex_data.get('ai_extra', []))
    exercises = ex_data.get('exercises', {})

    hero = ('<div class="site-hero"><span class="badge">%s</span>'
            '<h1>第 %d 章　%s</h1><p class="sub">%s ｜ 建议 %d 学时 ｜ %d 个实训任务</p>'
            '<div class="kpis"><div class="kpi"><b>%d</b><span>学时</span></div>'
            '<div class="kpi"><b>%d</b><span>实训任务</span></div>'
            '<div class="kpi"><b>%d</b><span>知识节</span></div>'
            '<div class="kpi"><b>%d</b><span>真实报错</span></div></div></div>'
            % (escape(c['badge']), n, escape(c['title']), escape(m['name']), c['hours'], c['tasks'],
               c['hours'], c['tasks'], len(knowledge), len(errors)))
    goals_html = ''.join('<div class="site-goal"><b>%s目标</b><ul>%s</ul></div>'
                         % (k, ''.join('<li>%s</li>' % escape(x) for x in goals[k]))
                         for k in ('知识', '能力', '素养'))
    sec1 = ('<section class="site-sec" id="s1"><h2><span class="no">1</span>学习目标'
            '<span class="meta">知识 · 能力 · 素养</span></h2><div class="site-goals">%s</div></section>' % goals_html)
    sec2 = ('<section class="site-sec" id="s2"><h2><span class="no">2</span>需求工单'
            '<span class="meta">贯穿项目驱动</span></h2><div class="site-ticket">%s</div></section>' % escape(c['ticket']))
    sec3 = ('<section class="site-sec" id="s3"><h2><span class="no">3</span>知识储备'
            '<span class="meta">%d 节分层精讲 · %d 个可运行示例 · 代码可一键复制</span></h2>%s</section>'
            % (len(knowledge), sum(1 for k in knowledge if 'code' in k) + sum(len(k.get('codes', [])) for k in knowledge),
               ''.join(render_knowledge(k) for k in knowledge)))
    sec4 = ('<section class="site-sec" id="s4"><h2><span class="no">4</span>本章知识地图'
            '<span class="meta">速查与复盘</span></h2><div class="site-map">%s</div></section>'
            % ''.join('<div class="grp"><b>%s</b>%s</div>' % (escape(g), ''.join('<span>%s</span>' % escape(x) for x in items))
                      for g, items in map_items))
    tasks = []
    idx = 0
    for t in c['task_cards']:
        idx += 1
        title = re.sub(r'^任务\s*\d+-\d+\s*', '', t['title'])
        tasks.append('<div class="site-task"><h4>任务 %d-%d　%s</h4><ol>%s</ol><div class="check">验收：%s</div></div>'
                     % (n, idx, escape(title),
                        ''.join('<li>%s</li>' % escape(s) for s in t['steps']), escape(t['check'])))
    sec5 = ('<section class="site-sec" id="s5"><h2><span class="no">5</span>实训任务与验收'
            '<span class="meta">%d 张任务卡 · 100 分自评</span></h2>%s</section>' % (c['tasks'], ''.join(tasks)))
    errs = ''.join('<div class="site-err"><span class="msg">%s</span><p><b>原因：</b>%s</p><p><b>修复：</b>%s</p></div>'
                   % (escape(e['msg']), escape(e['cause']), escape(e['fix'])) for e in errors)
    sec6 = ('<section class="site-sec" id="s6"><h2><span class="no">6</span>高频报错与调试'
            '<span class="meta">%d 条真实诊断</span></h2>%s</section>' % (len(errors), errs))
    ex_html = []
    if c['exercises']:
        ex_html.append('<div class="site-ex-group"><h4>A. 基础巩固</h4><ol>%s</ol></div>'
                       % ''.join('<li>%s</li>' % escape(x) for x in c['exercises']))
    if exercises.get('concept'):
        ex_html.append('<div class="site-ex-group"><h4>B. 概念辨析（先判断，再上机验证）</h4><ol>%s</ol></div>'
                       % ''.join('<li>%s</li>' % escape(x) for x in exercises['concept']))
    if exercises.get('read'):
        ex_html.append('<div class="site-ex-group"><h4>C. 代码阅读（写出运行结果并解释）</h4><ol>%s</ol></div>'
                       % ''.join('<li>%s</li>' % escape(x) for x in exercises['read']))
    if exercises.get('code'):
        items = []
        for idx_q, item in enumerate(exercises['code'], 1):
            hint = ('<div class="hint">思路提示：%s</div>' % escape(item['hint'])) if item.get('hint') else ''
            ref = ('<details class="site-ref"><summary>参考代码（先独立完成后再展开）</summary>'
                   '<div class="ref-body">%s</div></details>' % code_block(item['ref']['cap'], item['ref']['src'])) if item.get('ref') else ''
            items.append('<li>%s%s%s</li>' % (escape(item['q']), hint, ref))
        ex_html.append('<div class="site-ex-group"><h4>D. 编程实战（附参考代码）</h4><ol>%s</ol></div>' % ''.join(items))
    ai = ''.join('<li><code>%s</code></li>' % escape(x) for x in ai_list)
    sec7 = ('<section class="site-sec" id="s7"><h2><span class="no">7</span>习题、自检与 AI 助学</h2>'
            '%s<h3 style="margin-top:20px;">AI 提问示例</h3><div class="site-ai"><ul>%s</ul></div>'
            '<p class="note">提示：先自己写出判断与代码，再用 AI 核对；所有建议需经 GCC 编译验证。</p></section>'
            % (''.join(ex_html), ai))
    sum_points = ('<ul class="site-summary-list">%s</ul>'
                  % ''.join('<li>%s</li>' % escape(x) for x in ex_data.get('summary_points', []))
                  if ex_data.get('summary_points') else '')
    sum_next = ('<div class="site-next">下一章衔接：%s</div>' % escape(ex_data['next'])
                if ex_data.get('next') else '')
    summary_html = '<div class="site-summary">%s%s%s</div>' % (escape(c['summary']), sum_points, sum_next)
    sec8 = ('<section class="site-sec" id="s8"><h2><span class="no">8</span>本章小结</h2>'
            '%s</section>' % summary_html)
    html = (header('chapters/ch%02d.html' % n, '第 %d 章 %s ·《C程序设计》' % (n, c['title']))
            + crumb([('首页', 'index.html'), ('课程目录', 'chapters.html'), ('第 %d 章' % n, None)], True)
            + '<main class="site-wrap">' + hero + sec1 + sec2 + sec3 + sec4 + sec5 + sec6 + sec7 + sec8 + '</main>'
            + pager(n) + footer(True))
    write('chapters/ch%02d.html' % n, html)
    print('built chapters/ch%02d.html: %d sections, %d errors' % (n, len(knowledge), len(errors)))


def build_outline():
    rows = []
    for m in COURSE['modules']:
        chs = '、'.join('第 %d 章 %s' % (n, next(c['title'] for c in CHAPTERS if c['n'] == n)) for n in m['chapters'])
        rows.append('<tr><td class="c">%d</td><td>%s</td><td>%s</td><td class="n">%d 学时</td>'
                    '<td class="n">%d 个任务</td></tr>' % (m['idx'], escape(m['name']), escape(chs), m['hours'], m['tasks']))
    stages = [
        ('第 1 阶段 · 入门（第 1–3 章，16 学时）', '跑通编译运行，掌握数据类型、运算与格式化输入输出，交付「成员登记表」。'),
        ('第 2 阶段 · 逻辑（第 4–5 章，14 学时）', '掌握选择、循环与边界用例法，交付「成绩分组审核器」与「批量统计器」。'),
        ('第 3 阶段 · 构造数据（第 6 章，8 学时）', '掌握数组与字符串安全，交付「成绩排序与姓名匹配器」。'),
        ('第 4 阶段 · 模块化（第 7–8 章，12 学时）', '掌握函数拆分、作用域与预处理配置，交付「成绩统计模块四件套」与 config.h。'),
        ('第 5 阶段 · 内存建模（第 9–10 章，14 学时）', '掌握指针、动态内存与结构体，交付「动态成绩表」与 Member 结构体建模。'),
        ('第 6 阶段 · 持久化与实战（第 11–12 章，8 学时）', '掌握文件读写、调试四步法，四轮迭代交付「学生成绩管理系统」。'),
    ]
    st = ''.join('<div class="site-task"><h4>%s</h4><p style="margin:0;font-size:13px;color:#5a6675;">%s</p></div>' % (escape(a), escape(b))
                 for a, b in stages)
    html = (header('companion/learn-outline.html', '学习提纲 ·《C程序设计》')
            + crumb([('首页', 'index.html'), ('学习提纲', None)], True)
            + '<main class="site-wrap"><div class="site-title"><h1>《C程序设计》系统学习提纲</h1>'
            '<p class="lead">按 <b>6 个阶段 · %d 个模块 · %d 章 · %d 学时</b> 推进，每阶段以可运行的控制台作品作为验收。'
            '本提纲与课程目录一一对应，建议先通读再按章节顺序学习。</p></div>'
            % (len(COURSE['modules']), COURSE['chapters'], COURSE['hours'])
            + ('<section class="site-sec"><h2><span class="no">1</span>六阶段学习路线</h2>%s</section>' % st)
            + ('<section class="site-sec"><h2><span class="no">2</span>模块与学时对照</h2>'
               '<table class="site-tbl"><thead><tr><th class="c">模块</th><th>名称</th><th>涵盖章节</th>'
               '<th class="c">学时</th><th class="c">任务</th></tr></thead><tbody>%s</tbody></table></section>' % ''.join(rows))
            + '<section class="site-sec"><h2><span class="no">3</span>通关标准</h2><ul>'
            + '<li>每章全部代码可在 <code>gcc -std=c11 -Wall</code> 下零错误编译。</li>'
            + '<li>每张任务卡按验收清单逐项勾选，保留运行截图或输出记录。</li>'
            + '<li>能独立解释本章 3 条真实报错的原因与修复步骤。</li>'
            + '<li>第 12 章综合实战可脱离教材独立完成并通过 100 分自评。</li></ul></section>'
            + '</main>' + footer(True))
    write('companion/learn-outline.html', html)
    print('built companion/learn-outline.html')


def build_tasks():
    blocks = []
    total = 0
    for c in CHAPTERS:
        cards = []
        for i, t in enumerate(c['task_cards'], 1):
            total += 1
            title = re.sub(r'^任务\s*\d+-\d+\s*', '', t['title'])
            cards.append('<div class="site-task"><h4>任务 %d-%d（第 %d 章）　%s</h4><ol>%s</ol>'
                         '<div class="check">验收：%s</div></div>'
                         % (c['n'], i, c['n'], escape(title),
                            ''.join('<li>%s</li>' % escape(s) for s in t['steps']), escape(t['check'])))
        blocks.append('<section class="site-sec"><h2><span class="no">%02d</span>第 %d 章 · %s'
                      '<span class="meta">%d 张卡</span></h2>%s</section>'
                      % (c['n'], c['n'], escape(c['title']), c['tasks'], ''.join(cards)))
    html = (header('companion/tasks.html', '学习任务卡 ·《C程序设计》')
            + crumb([('首页', 'index.html'), ('学习任务卡', None)], True)
            + '<main class="site-wrap"><div class="site-title"><h1>学习任务卡（学习者认领 · 自学通关）</h1>'
            '<p class="lead">全书共 <b>%d 张任务卡</b>。每张卡给出「在哪儿 / 练什么 / 照着做 / 交出什么 / 验收标准」，'
            '按顺序做完即完成对应章节的实训。建议把勾选结果抄进实训报告。</p></div>' % total
            + ''.join(blocks) + '</main>' + footer(True))
    write('companion/tasks.html', html)
    print('built companion/tasks.html, %d cards' % total)


def build_appendix():
    ascii_rows = [(32, 'Space'), *[(i, chr(i)) for i in range(33, 127)]]
    ascii_html = ''.join('<tr><td class="c">%d</td><td class="c">%s</td></tr>'
                         % (v, escape(ch if ch != '"' else '&quot;')) for v, ch in ascii_rows)
    prec = [
        ('1', '()  []  ->  .  后置 ++ --', '括号与成员访问，优先级最高'),
        ('2', '前置 ++ --  + -  !  ~  *  &  sizeof', '一元运算，右结合'),
        ('3', '*  /  %', '乘除取余，左结合'),
        ('4', '+  -', '加减，左结合'),
        ('5', '<<  >>', '位左移/右移'),
        ('6', '<  <=  >  >=', '关系比较'),
        ('7', '==  !=', '相等比较'),
        ('8', '&', '按位与'),
        ('9', '^', '按位异或'),
        ('10', '|', '按位或'),
        ('11', '&&', '逻辑与（短路）'),
        ('12', '||', '逻辑或（短路）'),
        ('13', '?:', '条件表达式，右结合'),
        ('14', '=  +=  -=  *=  /=  %=  &=  ^=  |=  <<=  >>=', '赋值，右结合'),
        ('15', ',', '逗号表达式，优先级最低'),
    ]
    prec_html = ''.join('<tr><td class="c">%s</td><td><code>%s</code></td><td>%s</td></tr>'
                        % (escape(a), escape(b), escape(c)) for a, b, c in prec)
    lib = [
        ('stdio.h', 'printf, scanf, getchar, putchar, fopen, fclose, fprintf, fscanf, fgets, fputs'),
        ('stdlib.h', 'malloc, calloc, realloc, free, exit, atoi, atof, rand, srand'),
        ('string.h', 'strlen, strcpy, strncpy, strcat, strcmp, strncmp, memset, memcpy, strchr'),
        ('math.h', 'sqrt, pow, fabs, ceil, floor, round（链接时需 -lm）'),
        ('ctype.h', 'isdigit, isalpha, islower, isupper, toupper, tolower'),
        ('time.h', 'time, clock, srand 播种常用 time(NULL)'),
    ]
    lib_html = ''.join('<tr><td><code>%s</code></td><td>%s</td></tr>' % (escape(h), escape(f))
                       for h, f in lib)
    errs = []
    for c in CHAPTERS:
        for e in c['errors']:
            errs.append('<div class="site-err"><span class="msg">%s</span><p><b>第 %d 章 · 原因：</b>%s</p>'
                        '<p><b>修复：</b>%s</p></div>' % (escape(e['msg']), c['n'], escape(e['cause']), escape(e['fix'])))
    debug = [
        ('编译全部警告', 'gcc -std=c11 -Wall -Wextra main.c -o main.exe'),
        ('带调试信息编译', 'gcc -std=c11 -g -Wall main.c -o main.exe'),
        ('GDB 启动与运行', 'gdb main.exe → break main → run → next / step → print 变量名 → quit'),
        ('Linux/macOS 链接数学库', 'gcc -std=c11 main.c -lm -o main'),
        ('Windows 查看文件编码', 'chcp 65001（切换 UTF-8 控制台）'),
    ]
    dbg_html = ''.join('<tr><td>%s</td><td><code>%s</code></td></tr>' % (escape(a), escape(b)) for a, b in debug)
    exam = [
        ('C 语言基础与数据类型', '第 1–2 章', '常量、变量、表达式、sizeof、混合运算'),
        ('顺序、选择、循环', '第 3–5 章', 'printf/scanf、if/switch、三种循环与 break/continue'),
        ('数组与字符串', '第 6 章', '一维/二维数组、字符数组、string.h'),
        ('函数与预处理', '第 7–8 章', '函数原型、参数传递、递归、宏与文件包含'),
        ('指针、结构体与文件', '第 9–11 章', '指针运算、动态内存、struct、fopen/fread'),
    ]
    ex_html = ''.join('<tr><td>%s</td><td class="c">%s</td><td>%s</td></tr>'
                      % (escape(a), escape(b), escape(c)) for a, b, c in exam)
    html = (header('companion/appendix.html', '附件册 ·《C程序设计》')
            + crumb([('首页', 'index.html'), ('附件册', None)], True)
            + '<main class="site-wrap"><div class="site-title"><h1>附件册 · 速查与排错</h1>'
            + '<p class="lead">集中收录 ASCII 码表、运算符优先级、标准库函数、全书真实报错、调试命令与等级考试对照，'
            + '便于复习与课堂上快速定位。</p></div>'
            + '<section class="site-sec"><h2><span class="no">1</span>运算符优先级（由高到低）</h2>'
            + '<table class="site-tbl"><thead><tr><th class="c">级</th><th>运算符</th><th>说明</th></tr></thead>'
            + '<tbody>%s</tbody></table></section>' % prec_html
            + '<section class="site-sec"><h2><span class="no">2</span>常用标准库函数</h2>'
            + '<table class="site-tbl"><thead><tr><th>头文件</th><th>常用函数</th></tr></thead>'
            + '<tbody>%s</tbody></table></section>' % lib_html
            + '<section class="site-sec"><h2><span class="no">3</span>常见错误与调试命令</h2>'
            + '<table class="site-tbl"><thead><tr><th>用途</th><th>命令 / 操作</th></tr></thead>'
            + '<tbody>%s</tbody></table></section>' % dbg_html
            + '<section class="site-sec"><h2><span class="no">4</span>全书真实报错索引</h2>%s</section>' % ''.join(errs)
            + '<section class="site-sec"><h2><span class="no">5</span>全国计算机等级考试二级 C 对照</h2>'
            + '<table class="site-tbl"><thead><tr><th>考点</th><th class="c">对应章节</th><th>覆盖内容</th></tr></thead>'
            + '<tbody>%s</tbody></table></section>' % ex_html
            + '<section class="site-sec"><h2><span class="no">6</span>ASCII 可打印字符表（32–126）</h2>'
            + '<table class="site-tbl"><thead><tr><th class="c">十进制</th><th class="c">字符</th></tr></thead>'
            + '<tbody>%s</tbody></table></section>' % ascii_html
            + '</main>' + footer(True))
    write('companion/appendix.html', html)
    print('built companion/appendix.html, %d errors' % len(errs))


def build_data_and_readme():
    data = {
        "site": "《C程序设计》课程教学网站",
        "total_hours": COURSE['hours'],
        "modules": len(COURSE['modules']),
        "chapters": COURSE['chapters'],
        "tasks": COURSE['tasks'],
        "project": COURSE['project'],
        "compiler": COURSE['compiler'],
        "module_list": COURSE['modules'],
        "chapter_list": [{"n": c['n'], "title": c['title'], "hours": c['hours'],
                          "tasks": c['tasks'], "module": c['module'],
                          "page": "chapters/ch%02d.html" % c['n']} for c in CHAPTERS],
    }
    write('data/site-data.json', json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    readme = """# 《C程序设计》课程教学网站 · 目录结构与使用说明

> 由 12 章新编 8 段式正文 ＋ 3 份配套学习文档整理而成：**3 个门户页 ＋ 12 个章节页 ＋ 3 个配套文档页 ＋ 1 套站点资源**。
> 面向学习者：章节页读正文、学习提纲定路线、学习任务卡一张张做完并勾选验收。
> 设计原则：零动画、零第三方库、深蓝扁平界面、代码块按 C 语法着色并支持一键复制、打印友好、可离线打开。

## 一、目录结构

```
C程序设计-教学网站/
├── index.html                     课程首页（课程定位 / 8 段式流程 / 模块导航 / 代码规范 / 双 AI / 使用说明）
├── chapters.html                  课程目录（8 模块 × 12 章，支持关键词筛选）
├── resources.html                 配套资源（教学文档 / 代码与工程 / 关键数据 / 合规说明）
├── README.md                      本文件
├── assets/css/site.css            站点统一样式（含 C 代码着色、8 段式组件、扩充教材组件、打印样式）
├── assets/js/site.js              站点脚本（代码复制、目录筛选；无动画）
├── data/site-data.json            课程结构数据（模块 / 章节 / 学时 / 任务）
├── content_data.py                原 8 段式课程骨架与任务卡数据
├── content_expand.py              12 章扩充教材数据汇总入口
├── expand_ch01_03.py … ch10_12.py 分章扩充数据（分层精讲 / 对照表 / 易错点 / FAQ / 分级习题）
├── tools_build_site.py            全站幂等构建器（合并 content_data 与 content_expand）
├── chapters/ch01.html … ch12.html 12 个章节页（＝教材各章 8 段式正文，含扩充精讲）
└── companion/
    ├── learn-outline.html         学习提纲（六阶段学习路线）
    ├── tasks.html                 %d 张学习任务卡（学习者认领 · 自学通关）
    └── appendix.html              附件册（ASCII / 优先级 / 标准库 / 真实报错 / 调试命令 / 二级对照）
```

## 二、课程结构

**%d 个教学模块 · %d 章 · %d 学时 · %d 个实训任务**；贯穿项目：%s；环境：%s。

| 模块 | 名称 | 章范围 | 学时 | 任务 |
|---|---|---|---:|---:|
""" % (COURSE['tasks'], len(COURSE['modules']), COURSE['chapters'], COURSE['hours'], COURSE['tasks'],
       COURSE['project'], COURSE['compiler'])
    for m in COURSE['modules']:
        readme += '| %d | %s | 第 %s 章 | %d | %d |\n' % (
            m['idx'], m['name'], '–'.join([str(min(m['chapters'])), str(max(m['chapters']))]), m['hours'], m['tasks'])
    n_sec = sum(len(c['knowledge']) + len(EXPAND.get(c['n'], {}).get('sections', [])) for c in CHAPTERS)
    n_code = sum(
        sum(1 for k in c['knowledge'] if 'code' in k)
        + sum(len(k.get('codes', [])) for k in c['knowledge'])
        + sum(1 for k in EXPAND.get(c['n'], {}).get('sections', []) if 'code' in k)
        + sum(len(k.get('codes', [])) for k in EXPAND.get(c['n'], {}).get('sections', []))
        + sum(1 for q in EXPAND.get(c['n'], {}).get('exercises', {}).get('code', []) if q.get('ref'))
        for c in CHAPTERS)
    n_err = sum(len(c['errors']) + len(EXPAND.get(c['n'], {}).get('errors_extra', [])) for c in CHAPTERS)
    n_ex = sum(
        len(c['exercises'])
        + sum(len(EXPAND.get(c['n'], {}).get('exercises', {}).get(k, []))
              for k in ('concept', 'read', 'code'))
        for c in CHAPTERS)
    readme += """
## 三、每章 8 段式体例

① 章首徽标与统计 → ② 知识·能力·素养目标 → ③ 需求工单 → ④ 知识储备（分节 + C 语法着色 + 一键复制）→ ⑤ 知识地图速查 → ⑥ 实训任务卡与验收标准 → ⑦ 真实 GCC 报错与调试 → ⑧ 习题、自检、AI 提问示例与本章小结。

**零基础扩充版**：全书共 **%d 个知识节、%d 个可编译示例、%d 条真实报错诊断、%d 道分级习题**（基础巩固 / 概念辨析 / 代码阅读 / 编程实战并附可折叠参考代码）。
每节按「是什么 → 为什么 → 怎么用 → 常见陷阱」展开，配对照表、易错提示与初学者常见疑问；示例统一按 C11 / GCC 编写，可在 `gcc -std=c11 -Wall` 下直接编译运行。

## 四、怎么用

- **打开**：双击 `index.html`，或把整个目录放到任意静态服务器 / GitHub Pages 根目录。
- **选章**：`chapters.html` 顶部输入框支持章号、章名、模块关键词筛选，Esc 清空。
- **复制代码**：每个代码块右上角纯图标按钮，复制内容不含按钮文字。
- **打印**：打印或导出 PDF 时自动隐藏导航、翻页、页脚与复制按钮；FAQ 与参考代码自动展开。
- **重建**：修改 `content_data.py` 或 `expand_ch*.py` 后执行 `python tools_build_site.py` 即可幂等重生成全站。

## 五、合规提示

正文为面向教学的新编内容，配合 Qoder CN 与 DeepSeek 双 AI 使用；对外发布前请按学校与出版社规范复核。
""" % (n_sec, n_code, n_err, n_ex)
    write('README.md', readme)
    print('built data/site-data.json and README.md')


if __name__ == '__main__':
    build_index()
    build_chapters_index()
    build_resources()
    for c in CHAPTERS:
        build_chapter(c)
    build_outline()
    build_tasks()
    build_appendix()
    build_data_and_readme()
    print('DONE: %d chapters, %d hours, %d tasks' % (COURSE['chapters'], COURSE['hours'], COURSE['tasks']))
