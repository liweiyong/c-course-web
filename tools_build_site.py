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
    """按《Java程序设计》参考站首页七段式版式重构，内容全部采用 C 课程真实口径。"""
    p = []
    hd = header('index.html', '《C程序设计》课程教学网站 · 课程首页')
    hd = hd.replace('<link rel="stylesheet"',
                    '<meta name="description" content="《C程序设计》课程教学网站：高职计算机类专业零基础课程，'
                    '72 学时、8 个教学模块、12 章、26 个实训任务，含完整章节页面、课程目录与配套资源。">\n'
                    '<link rel="stylesheet"', 1)
    p.append(hd)
    p.append(crumb([('首页', None)]))
    p.append('<main class="site-wrap">')

    # 顶部标题区
    p.append(
        '<div class="site-title">'
        '<h1>《C程序设计》课程</h1>'
        '<p class="lead">高职计算机类专业 · <b>零基础适用</b> · 项目任务驱动体例 · 共 <b>%d 学时</b>，'
        '按"<b>%d 个教学模块 · %d 章 · %d 个实训任务</b>"组织教学。每一章都是一条完整的业务线：'
        '从需求做到可编译运行的程序，代码逐行可跑、GCC 报错原文可查。</p>'
        '<p class="site-crumbs-line">技术底座：Dev-C++ / VS Code ＋ MinGW-w64（GCC 13.x）＋ C11 标准 ＋ GDB 调试'
        '　｜　贯穿项目：%s　｜　双 AI 教学：Qoder CN ＋ DeepSeek</p>'
        '<div class="site-chips">'
        '<span class="site-chip b">%d 个教学模块</span>'
        '<span class="site-chip b">%d 章</span>'
        '<span class="site-chip b">%d 个实训任务</span>'
        '<span class="site-chip g">8 段式统一体例</span>'
        '<span class="site-chip g">代码零占位</span>'
        '<span class="site-chip o">双 AI 融入每个任务</span>'
        '</div>'
        '<div class="site-actions">'
        '<a class="site-btn" href="chapters.html">进入课程目录</a>'
        '<a class="site-btn ghost" href="resources.html">配套资源</a>'
        '<a class="site-btn ghost" href="companion/learn-outline.html">学习提纲</a>'
        '<a class="site-btn ghost" href="companion/tasks.html">学习任务卡</a>'
        '</div></div>'
        % (COURSE['hours'], len(COURSE['modules']), COURSE['chapters'], COURSE['tasks'],
           escape(COURSE['project']), len(COURSE['modules']), COURSE['chapters'], COURSE['tasks'])
    )

    # 一、课程概览
    p.append(
        '<div class="site-sec"><h2><span class="no">一</span>课程概览</h2>'
        '<div class="site-grid2"><div>'
        '<h3>课程定位</h3>'
        '<p>面向高职计算机类专业零基础学生，以"能做出东西"为目标组织内容：每章围绕一条真实业务线展开，'
        '从情境导入出发，经知识储备、实训任务、报错诊断，落到可编译运行的控制台交付物。</p>'
        '<p>C 语言把"<b>数据怎么存、程序怎么跑、内存怎么用</b>"摊开给初学者看。它不依赖庞大框架，'
        '却能解释后续 Java、Python、Kotlin 中的数组、栈帧、引用与异常；全书聚焦三件事：'
        '把语言基础打牢、把指针与动态内存用稳、用结构体与文件做出可持久化的管理程序。</p>'
        '<p class="note">贯穿项目：%s。从第 1 章的个人名片到第 12 章的学生成绩管理系统，'
        '同一条业务线逐章生长，最终交付菜单驱动的完整控制台应用。</p>'
        '</div><div>'
        '<h3>技术底座（全书统一）</h3>'
        '<table class="site-tbl"><thead><tr><th style="width:108px;">类别</th><th>选定技术</th></tr></thead>'
        '<tbody>'
        '<tr><td>开发工具</td><td>Dev-C++ 5.11 或 VS Code ＋ C/C++ 扩展 ＋ Git</td></tr>'
        '<tr><td>语言标准</td><td>C11（ISO/IEC 9899:2011），编译参数 <code>-std=c11</code></td></tr>'
        '<tr><td>编译器</td><td>GCC 13.x（MinGW-w64），统一开启 <code>-Wall</code> 并关注每条警告</td></tr>'
        '<tr><td>调试工具</td><td>GDB（<code>gcc -g -Wall</code>）＋ IDE 断点与变量监视</td></tr>'
        '<tr><td>构建方式</td><td><code>gcc -std=c11 -Wall -g main.c -o main</code>，零第三方库</td></tr>'
        '<tr><td>贯穿数据</td><td>%s（成员姓名、成绩、活动分类跨章口径一致）</td></tr>'
        '</tbody></table>'
        '</div></div></div>'
        % (escape(COURSE['project']), escape(COURSE['project']))
    )

    # 二、8 段式教学流程
    flow = [
        ('一', '学习目标', '知道本章要会什么（知识 / 能力 / 素养三类目标，逐条可检验）'),
        ('二', '需求工单', '进入贯穿项目的一条真实需求，明确本章要交付什么程序'),
        ('三', '知识储备', '按小节学够完成任务所必需的知识点，配可编译 C 示例'),
        ('四', '本章知识地图', '用分组速查表核对本章知识点是否全部覆盖，便于考前复盘'),
        ('五', '实训任务与验收', '按任务卡动手做，逐条勾选 100 分制验收标准'),
        ('六', '高频报错与调试', '对照真实 GCC 报错原文，先查行号与符号，再定位根因'),
        ('七', '习题、自检与 AI 助学', '完成巩固题，用 AI 提问示例追问概念与变式，人工验证结论'),
        ('八', '本章小结', '一页收束核心结论，跑通全部代码后再进入下一章'),
    ]
    flow_rows = ''.join('<tr><td class="c">%s</td><td>%s</td><td>%s</td></tr>'
                        % (a, escape(b), escape(c)) for a, b, c in flow)
    p.append(
        '<div class="site-sec"><h2><span class="no">二</span>8 段式教学流程</h2>'
        '<p>每一章都按下面的固定顺序写，学生跟着走一遍就能完成一章的学习闭环；'
        '每个实训任务内部再按"<b>要求 → 步骤 → 运行 → 讲解 → 改错 → AI 验证</b>"六件套展开。</p>'
        '<table class="site-tbl">'
        '<thead><tr><th style="width:52px;">序</th><th style="width:150px;">板块</th>'
        '<th>学生要完成的事</th></tr></thead><tbody>%s</tbody></table></div>' % flow_rows
    )

    # 三、模块与章节
    stages = [
        ('基础阶段', [1, 2, 3]),
        ('构造与模块化', [4, 5]),
        ('内存与持久化', [6, 7]),
        ('综合实战', [8]),
    ]
    st_rows = []
    for label, idxs in stages:
        ms = [m for m in COURSE['modules'] if m['idx'] in idxs]
        ch_n = sum(len(m['chapters']) for m in ms)
        hrs = sum(m['hours'] for m in ms)
        tsk = sum(m['tasks'] for m in ms)
        st_rows.append('<tr><td>%s</td><td class="c">%d</td><td class="c">%d</td>'
                       '<td class="c">%d</td><td class="c">%d</td></tr>'
                       % (label, len(ms), ch_n, hrs, tsk))
    mods = []
    for m in COURSE['modules']:
        lis = ''.join('<li><span class="n">第 %d 章</span><a href="chapters/ch%02d.html">%s</a></li>'
                      % (n, n, escape(next(c['title'] for c in CHAPTERS if c['n'] == n)))
                      for n in m['chapters'])
        first, last = min(m['chapters']), max(m['chapters'])
        mods.append(
            '<div class="site-modcard"><div class="hd"><b>%s</b>'
            '<span>第 %d–%d 章 · %d 章 · %d 学时 · %d 个任务</span></div><ul>%s</ul></div>'
            % (escape(m['name']), first, last, len(m['chapters']), m['hours'], m['tasks'], lis)
        )
    p.append(
        '<div class="site-sec"><h2><span class="no">三</span>模块与章节'
        '<span class="meta">共 %d 章 · %d 个实训任务</span></h2>'
        '<table class="site-tbl">'
        '<thead><tr><th>阶段</th><th class="c">模块数</th><th class="c">章数</th>'
        '<th class="c">学时</th><th class="c">实训任务</th></tr></thead>'
        '<tbody>%s</tbody></table>'
        '<p class="note">点击任意章名进入该章页面；也可以先到"课程目录"按关键词筛选。</p>'
        '<div class="site-cards">%s</div></div>'
        % (COURSE['chapters'], COURSE['tasks'], ''.join(st_rows), ''.join(mods))
    )

    # 四、代码与规范（两段示例逐字取自教材正文）
    c9 = CHAPTERS[8]['knowledge'][2]['code']
    c11 = CHAPTERS[10]['knowledge'][0]['code']
    code9 = code_block('第 9 章 · %s　·　逐字取自教材正文' % c9['cap'], c9['src'])
    code11 = code_block('第 11 章 · %s　·　逐字取自教材正文' % c11['cap'], c11['src'])
    p.append(
        '<div class="site-sec"><h2><span class="no">四</span>代码与规范</h2>'
        '<p>全书代码遵循三条硬规矩：<b>① 零占位</b>——所有代码都能直接复制进 Dev-C++ 或 GCC 编译运行；'
        '<b>② 报错原文</b>——"故意写错"的示例也贴真实编译器输出（如 <code>expected \';\' before</code>、'
        '<code>segmentation fault</code>）；<b>③ 口径一致</b>——跨章共用同一份贯穿项目数据'
        '（<code>%s</code>）。代码块按 C 语法着色：<b>关键字</b>、<b>类型</b>、<b>字符串</b>、'
        '<b>数字</b>、<b>注释</b>、<b>函数名</b>用不同颜色区分。</p>'
        '<p class="note">下面两段代码逐字取自教材正文，可点代码块右上角图标一键复制，直接粘进编辑器编译。</p>'
        '%s%s</div>'
        % (escape(COURSE['project']), code9, code11)
    )

    # 五、双 AI 教学
    p.append(
        '<div class="site-sec"><h2><span class="no">五</span>双 AI 教学</h2>'
        '<div class="site-grid2"><div>'
        '<h3>Qoder CN：编码期用</h3>'
        '<p>生成代码骨架、补全样板、给出多种写法对照。用法要点：先自己写一遍再让 AI 优化，'
        '然后把生成的代码"<b>读懂、跑通、改坏它</b>"。</p>'
        '</div><div>'
        '<h3>DeepSeek：答疑期用</h3>'
        '<p>解释 GCC 报错含义、追问指针与内存知识点、出变式题。用法要点：提问要带上'
        '"我做了什么 / 看到什么报错 / 期望什么"，别直接要答案。</p>'
        '</div></div>'
        '<p><b>人工验证要点（每处 AI 融入点都要做）</b>：跑通 → 读懂 → 改坏它。三条红线：'
        '<b>不代写</b>（作业与考核不许 AI 代做）、<b>不泄密</b>（不许把真实数据、账号密钥贴给外部模型）、'
        '<b>不盲信</b>（AI 给的代码必须经 GCC 编译验证）。</p></div>'
    )

    # 六、站点结构
    site_rows = [
        ('<code>index.html</code>', '课程首页（当前页）：课程概览、教学流程、模块导航、代码规范、双 AI 教学'),
        ('<code>chapters.html</code>', '课程目录：%d 个模块 × %d 章，含学时 / 任务 / 知识点，支持关键词筛选' % (len(COURSE['modules']), COURSE['chapters'])),
        ('<code>resources.html</code>', '配套资源：学习提纲、学习任务卡、附件册与编译环境说明'),
        ('<code>chapters/ch01.html … ch%02d.html</code>' % COURSE['chapters'], '%d 个章节页，即教材各章正文（含页内导航与上一章 / 下一章翻页）' % COURSE['chapters']),
        ('<code>companion/learn-outline.html</code>', '学习提纲：六阶段自学路线（含建议投入学时与通关标准）'),
        ('<code>companion/tasks.html</code>', '%d 个学习任务卡（学习者认领 · 自学通关）' % COURSE['tasks']),
        ('<code>companion/appendix.html</code>', '教材附件册（ASCII 表、运算符优先级、标准库、真实报错索引与二级对照）'),
        ('<code>assets/css/site.css</code><br><code>assets/js/site.js</code>', '站点统一样式与脚本（代码复制、目录筛选、打印适配）；零第三方库、零动画'),
    ]
    tbl_rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (a, b) for a, b in site_rows)
    p.append(
        '<div class="site-sec"><h2><span class="no">六</span>站点结构</h2>'
        '<p>站点与教材结构一一对应：3 个门户页 ＋ %d 个章节页 ＋ 3 个配套文档页。</p>'
        '<table class="site-tbl"><thead><tr><th style="width:262px;">页面</th><th>说明</th></tr></thead>'
        '<tbody>%s</tbody></table></div>' % (COURSE['chapters'], tbl_rows)
    )

    # 七、使用说明
    p.append(
        '<div class="site-sec"><h2><span class="no">七</span>使用说明</h2>'
        '<ol>'
        '<li>用浏览器打开 <code>index.html</code> 即进入课程首页；从"课程目录"选章，或在目录页顶部输入框按关键词筛选'
        '（支持章号、章名、模块名）。</li>'
        '<li>章节页内：按 <b>8 段式顺序</b>自上而下学习；页面底部是<b>上一章 / 下一章</b>翻页；'
        '代码块右上角图标可<b>一键复制</b>。</li>'
        '<li>需要纸面材料时，直接用浏览器<b>打印 / 导出 PDF</b>：站点导航自动隐藏，代码块不会被跨页截断。</li>'
        '</ol>'
        '<p class="note">本站点零依赖、零动画，双击 <code>index.html</code> 即可离线阅读，'
        '也可直接托管到 GitHub Pages 在线访问。</p></div>'
    )

    p.append('</main>')
    p.append('<nav class="site-pager"><div class="si"><span class="ph"></span>'
             '<a class="mid" href="chapters.html">进入课程目录</a><span class="ph"></span></div></nav>')
    p.append(footer())
    html = ''.join(p)
    write('index.html', html)
    print('built index.html')


def build_chapters_index():
    rows, blocks = [], []
    for m in COURSE['modules']:
        part_rows = []
        for n in m['chapters']:
            c = CHAPTERS[n - 1]
            kp = sum(len(k['h'].split('、')) for k in c['knowledge'])
            hay = '第 %d 章 %s %s' % (n, c['title'], m['name'])
            part_rows.append(
                '<tr data-text="%s"><td class="c">%02d</td><td><a href="chapters/ch%02d.html">%s</a></td>'
                '<td class="n">%d 学时</td><td class="n">%d 个任务</td><td class="n">%d 节</td>'
                '<td class="c"><a class="go" href="chapters/ch%02d.html">进入</a></td></tr>'
                % (escape(hay), n, n, escape(c['title']), c['hours'], c['tasks'], len(c['knowledge']), n))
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


def build_chapter(c):
    n = c['n']
    m = next(x for x in COURSE['modules'] if x['idx'] == c['module'])
    hero = ('<div class="site-hero"><span class="badge">%s</span>'
            '<h1>第 %d 章　%s</h1><p class="sub">%s ｜ 建议 %d 学时 ｜ %d 个实训任务</p>'
            '<div class="kpis"><div class="kpi"><b>%d</b><span>学时</span></div>'
            '<div class="kpi"><b>%d</b><span>实训任务</span></div>'
            '<div class="kpi"><b>%d</b><span>知识节</span></div>'
            '<div class="kpi"><b>%d</b><span>真实报错</span></div></div></div>'
            % (escape(c['badge']), n, escape(c['title']), escape(m['name']), c['hours'], c['tasks'],
               c['hours'], c['tasks'], len(c['knowledge']), len(c['errors'])))
    goals = ''.join('<div class="site-goal"><b>%s目标</b><ul>%s</ul></div>'
                    % (k, ''.join('<li>%s</li>' % escape(x) for x in c['goals'][k]))
                    for k in ('知识', '能力', '素养'))
    sec1 = ('<section class="site-sec" id="s1"><h2><span class="no">1</span>学习目标'
            '<span class="meta">知识 · 能力 · 素养</span></h2><div class="site-goals">%s</div></section>' % goals)
    sec2 = ('<section class="site-sec" id="s2"><h2><span class="no">2</span>需求工单'
            '<span class="meta">贯穿项目驱动</span></h2><div class="site-ticket">%s</div></section>' % escape(c['ticket']))
    kp = []
    for k in c['knowledge']:
        body = ''.join('<p>%s</p>' % escape(p) for p in k['p'])
        if 'code' in k:
            body += code_block(k['code']['cap'], k['code']['src'])
        kp.append('<h3>%s</h3>%s' % (escape(k['h']), body))
    sec3 = ('<section class="site-sec" id="s3"><h2><span class="no">3</span>知识储备'
            '<span class="meta">%d 节 · 代码可一键复制</span></h2>%s</section>' % (len(c['knowledge']), ''.join(kp)))
    mp = ''.join('<div class="site-map"><div class="grp"><b>%s</b>%s</div></div>'
                 % (escape(g), ''.join('<span>%s</span>' % escape(x) for x in items))
                 for g, items in c['map'])
    sec4 = ('<section class="site-sec" id="s4"><h2><span class="no">4</span>本章知识地图'
            '<span class="meta">速查与复盘</span></h2><div class="site-map">%s</div></section>'
            % ''.join('<div class="grp"><b>%s</b>%s</div>' % (escape(g), ''.join('<span>%s</span>' % escape(x) for x in items))
                      for g, items in c['map']))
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
                   % (escape(e['msg']), escape(e['cause']), escape(e['fix'])) for e in c['errors'])
    sec6 = ('<section class="site-sec" id="s6"><h2><span class="no">6</span>高频报错与调试'
            '<span class="meta">教材真实诊断</span></h2>%s</section>' % errs)
    ex = ''.join('<li>%s</li>' % escape(x) for x in c['exercises'])
    ai = ''.join('<li><code>%s</code></li>' % escape(x) for x in c['ai'])
    sec7 = ('<section class="site-sec" id="s7"><h2><span class="no">7</span>习题、自检与 AI 助学</h2>'
            '<h3>课后习题</h3><ol>%s</ol><h3>AI 提问示例</h3><div class="site-ai"><ul>%s</ul></div>'
            '<p class="note">提示：先自己写出判断与代码，再用 AI 核对；所有建议需经 GCC 编译验证。</p></section>' % (ex, ai))
    sec8 = ('<section class="site-sec" id="s8"><h2><span class="no">8</span>本章小结</h2>'
            '<div class="site-summary">%s</div></section>' % escape(c['summary']))
    html = (header('chapters/ch%02d.html' % n, '第 %d 章 %s ·《C程序设计》' % (n, c['title']))
            + crumb([('首页', 'index.html'), ('课程目录', 'chapters.html'), ('第 %d 章' % n, None)], True)
            + '<main class="site-wrap">' + hero + sec1 + sec2 + sec3 + sec4 + sec5 + sec6 + sec7 + sec8 + '</main>'
            + pager(n) + footer(True))
    write('chapters/ch%02d.html' % n, html)
    print('built chapters/ch%02d.html' % n)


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
├── assets/css/site.css            站点统一样式（含 C 代码着色、8 段式组件、打印样式）
├── assets/js/site.js              站点脚本（代码复制、目录筛选；无动画）
├── data/site-data.json            课程结构数据（模块 / 章节 / 学时 / 任务）
├── chapters/ch01.html … ch12.html 12 个章节页（＝教材各章 8 段式正文）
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
    readme += """
## 三、每章 8 段式体例

① 章首徽标与统计 → ② 知识·能力·素养目标 → ③ 需求工单 → ④ 知识储备（分节 + C 语法着色 + 一键复制）→ ⑤ 知识地图速查 → ⑥ 实训任务卡与验收标准 → ⑦ 真实 GCC 报错与调试 → ⑧ 习题、自检、AI 提问示例与本章小结。

## 四、怎么用

- **打开**：双击 `index.html`，或把整个目录放到任意静态服务器 / GitHub Pages 根目录。
- **选章**：`chapters.html` 顶部输入框支持章号、章名、模块关键词筛选，Esc 清空。
- **复制代码**：每个代码块右上角纯图标按钮，复制内容不含按钮文字。
- **打印**：打印或导出 PDF 时自动隐藏导航、翻页、页脚与复制按钮。
- **重建**：修改 `content_data.py` 后执行 `python tools_build_site.py` 即可幂等重生成全站。

## 五、合规提示

正文为面向教学的新编内容，配合 Qoder CN 与 DeepSeek 双 AI 使用；对外发布前请按学校与出版社规范复核。
"""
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
