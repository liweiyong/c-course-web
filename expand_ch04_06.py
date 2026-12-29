# -*- coding: utf-8 -*-
"""第 4–6 章扩充教材数据（零基础分层精讲）。"""

EXPAND = {}

EXPAND[4] = {
    "goals_extra": {
        "知识": ["掌握多分支 if 阶梯与 switch-case 的适用条件", "理解悬空 else 就近配对规则与 switch 穿透现象"],
        "能力": ["把复杂的业务评级规则拆成互斥且边界清晰的条件", "用 switch 写出带 default 保护的菜单分发程序"],
        "素养": ["把业务边界写成可测试的判定表，避免遗漏 60、75、90 等关键分值", "用花括号统一所有分支体，消除可读性歧义"],
    },
    "map_extra": [
        ("第四组 · 条件构造", ["关系表达式", "逻辑与 && / 或 || / 非 !", "短路求值保护", "德摩根律化简"]),
        ("第五组 · 分支语句", ["if / else if / else 阶梯", "switch-case-break-default", "条件运算符 ?:", "嵌套与悬空 else"]),
        ("第六组 · 测试思维", ["边界值 0/60/75/90/100", "非法输入处理", "判定表覆盖"]),
    ],
    "sections": [
        {
            "h": "4.4 构造准确条件：复合逻辑与短路保护",
            "p": [
                "选择结构的灵魂是条件表达式。单个关系往往不够，真实业务需要把多个条件组合：成绩及格且出勤达标才可评优，写作 score >= 60 && attendance >= 80；性别为男或年龄满 18 岁，写作 gender == 'M' || age >= 18。",
                "组合条件时建议主动加括号明确分组，例如 (score >= 60 && score < 90) || is_bonus。逻辑非 ! 用来反转条件，如 !(score < 60) 等价于 score >= 60，但直接写后者更易懂。",
                "德摩根律告诉我们 !(A && B) 等价于 !A || !B，!(A || B) 等价于 !A && !B。当条件里出现「并非两者都满足」这类表述时可用来化简。更重要的是短路特性：&& 左侧为假时右侧不执行，因此可以把「安全守卫」放在左侧，例如 if (count > 0 && total / count >= 60)。",
            ],
            "table": {
                "cap": "表 4-1　常见业务条件写法对照",
                "head": ["自然语言描述", "正确 C 表达式", "常见错写"],
                "rows": [
                    ["成绩在 60 到 100 之间", "score >= 60 && score <= 100", "60 <= score <= 100"],
                    ["成绩小于 60 或大于 100", "score < 60 || score > 100", "score < 60 && score > 100"],
                    ["既不优秀也不及格", "!(score >= 90) && !(score < 60)", "score != 90 && score != 60"],
                    ["分母非零且比值达标", "n > 0 && (double)sum / n >= 60", "sum / n >= 60 && n > 0"],
                ],
            },
            "codes": [
                {
                    "cap": "例 4-4　condition.c：复合条件与短路保护",
                    "src": r'''#include <stdio.h>

int main(void) {
    int score = 88, attendance = 85, count = 0, sum = 0;

    if (score >= 60 && attendance >= 80) {
        printf("具备评优资格\n");
    }
    if (count > 0 && (double)sum / count >= 60) {
        printf("平均分及格\n");
    } else {
        printf("无有效成绩或平均分不及格（避免了除零）\n");
    }
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "把可能出错的运算放在 && 的右侧",
                "items": [
                    "if (count > 0 && sum / count > 60)：count 为 0 时右侧不执行，安全。",
                    "反过来写成 if (sum / count > 60 && count > 0)：先除零再判断，程序会崩溃。",
                    "指针判空同理：p != NULL && p->score > 60 才安全。",
                ],
            },
        },
        {
            "h": "4.5 if 阶梯：多分支与边界不重不漏",
            "p": [
                "当分支超过两个，使用 if / else if / else 阶梯：条件从上到下依次求值，第一个成立的分支执行后立即跳出整条阶梯，后面的分支不再判断。因此条件必须按逻辑顺序排列，并把范围窄的、要求高的条件放在前面。",
                "以成绩评级为例：先判 >= 90（优秀），再判 >= 75（良好），再判 >= 60（及格），最后 else（不及格）。因为 >= 90 已在前面被截走，进入第二个分支时必然满足 score < 90，所以不必重复写 score >= 75 && score < 90。这种「不重不漏」的设计叫互斥完备划分。",
                "else 不是必需的，但强烈建议保留：即使暂时没有动作，写 else { /* 非法输入 */ } 也能提醒自己处理边界外情况。每个分支体无论多少行都加花括号，可避免日后新增语句时误改变控制范围。",
            ],
            "codes": [
                {
                    "cap": "例 4-5　grade_level.c：互斥完备的成绩评级阶梯",
                    "src": r'''#include <stdio.h>

int main(void) {
    int score;
    const char *level;

    printf("请输入成绩(0-100)：");
    if (scanf("%d", &score) != 1 || score < 0 || score > 100) {
        printf("输入无效。\n");
        return 1;
    }
    if (score >= 90) {
        level = "优秀";
    } else if (score >= 75) {
        level = "良好";
    } else if (score >= 60) {
        level = "及格";
    } else {
        level = "不及格";
    }
    printf("%d 分 → %s\n", score, level);
    return 0;
}''',
                },
            ],
            "table": {
                "cap": "表 4-2　成绩评级判定表（测试用例）",
                "head": ["输入", "期望输出", "覆盖意图"],
                "rows": [
                    ["0", "不及格", "下边界"],
                    ["59", "不及格", "及格线下方邻近值"],
                    ["60", "及格", "及格线本身"],
                    ["74 / 75", "及格 / 良好", "良好线两侧"],
                    ["89 / 90", "良好 / 优秀", "优秀线两侧"],
                    ["100", "优秀", "上边界"],
                    ["-1 / 101 / abc", "输入无效", "非法输入"],
                ],
            },
        },
        {
            "h": "4.6 switch-case：等值匹配与穿透陷阱",
            "p": [
                "switch 适合「一个表达式与若干固定常量比较」的场景，例如菜单选项 1～4、成绩等级字符 'A'～'D'、星期数字。switch 后的表达式结果必须是整型或枚举类型（char 也算整型），case 后面必须是常量表达式，不能写变量或范围条件（如 case score >= 90: 是语法错误）。",
                "case 只是「入口标签」，并不自动跳出。执行完一个 case 的语句后会继续往下「穿透」执行后续 case，直到遇到 break 或 switch 结束。因此除刻意利用穿透让多个选项共享同一处理外，每个 case 末尾都应写 break;。",
                "default 是没有任何 case 匹配时的兜底分支，位置可放在开头、中间或末尾，课程约定放在最后。良好的 switch 一定要写 default，用于提示非法选项，避免用户输错后程序毫无反应。",
            ],
            "codes": [
                {
                    "cap": "例 4-6　menu_switch.c：菜单分发与故意穿透示例",
                    "src": r'''#include <stdio.h>

int main(void) {
    int choice;
    printf("1.录入成绩  2.查询成绩  3.退出\n请选择：");
    if (scanf("%d", &choice) != 1) {
        printf("输入无效。\n");
        return 1;
    }
    switch (choice) {
        case 1:
            printf("执行：录入成绩\n");
            break;
        case 2:
            printf("执行：查询成绩\n");
            break;
        case 3:
            printf("程序结束\n");
            break;
        case 4:                 /* 与 case 5 共享处理：刻意穿透 */
        case 5:
            printf("4/5 为预留功能，暂未开放\n");
            break;
        default:
            printf("无效选项，请输入 1-5\n");
            break;
    }
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "switch 的三个硬限制",
                "items": [
                    "switch 条件不能是 double 或字符串，只支持整型/字符/枚举。",
                    "case 后必须是编译期常量，不能是变量或区间；区间判断请用 if-else 阶梯。",
                    "漏写 break 会造成穿透，是初学者菜单「输入 1 却把 2、3 都执行一遍」的根因。",
                ],
            },
        },
        {
            "h": "4.7 嵌套 if 与悬空 else：就近配对规则",
            "p": [
                "一个分支内部再写选择结构称为嵌套 if，常用于先做资格判定、再做等级细分的业务，例如「先判断是否及格，及格后再判断是否优秀」。嵌套层级建议不超过两层，超过时优先拆成函数或改用 if-else 阶梯，避免代码变成「金字塔」。",
                "C 语言规定：else 总是与「同一层内离它最近、尚未匹配的 if」配对，与缩进无关。这叫悬空 else 问题。下面第一段代码里，else 实际属于内层 if (b > 0)，而不是看起来对齐的外层 if (a > 0)。",
                "消除歧义的唯一可靠办法：无论分支体是否只有一行，一律加大括号 { }。这既是本课程的代码规范，也是团队协作的通用底线。",
            ],
            "codes": [
                {
                    "cap": "例 4-7　dangling_else.c：悬空 else 与花括号修正",
                    "src": r'''#include <stdio.h>

int main(void) {
    int a = 0, b = 1;

    /* 易错写法：else 就近匹配内层 if (b > 0)，缩进具有误导性 */
    if (a > 0)
        if (b > 0)
            printf("A\n");
    else
        printf("B\n");          /* 实际不会输出 B */

    /* 规范写法：用花括号明确层次 */
    if (a > 0) {
        if (b > 0) {
            printf("A\n");
        }
    } else {
        printf("外层条件不成立：C\n");   /* 输出 C */
    }
    return 0;
}''',
                },
            ],
        },
        {
            "h": "4.8 条件运算符 ?: 与分支写法选择",
            "p": [
                "条件运算符 cond ? expr1 : expr2 是表达式而非语句，因此可以用在赋值右侧或 printf 参数中，例如 printf(\"%s\\n\", score >= 60 ? \"及格\" : \"不及格\")。它只计算被选中的一个分支，具有与 if-else 类似的短路特性。",
                "适合用 ?: 的场景是「二选一且结果简短」；若要执行多条语句、涉及输入输出、或存在三层以上嵌套，应改用 if-else，因为嵌套的 ?: 极其难读。",
                "在 switch 与 if 之间选择的原则：等值枚举、固定选项用 switch；范围判断、复合逻辑、浮点比较一律用 if-else。两者不是替代关系，而是各司其职。",
            ],
            "codes": [
                {
                    "cap": "例 4-8　ternary.c：条件运算符的恰当用法",
                    "src": r'''#include <stdio.h>

int main(void) {
    int score = 86;
    const char *state = score >= 60 ? "及格" : "不及格";
    int fee = score >= 90 ? 0 : 25;   /* 优秀免会费 */

    printf("状态：%s，会费：%d 元\n", state, fee);
    printf("绝对值：%d\n", score >= 0 ? score : -score);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "note",
                "title": "可读性优先于「代码短」",
                "items": [
                    "不要为了少写几行把三层判断塞进嵌套 ?: 里，课程规定 ?: 最多一层。",
                    "分支体超过 1 条语句时必须用花括号，哪怕暂时只有一条也建议加上。",
                ],
            },
        },
        {
            "h": "4.9 选择结构综合实战：社团活动报名审核器",
            "p": [
                "把 if 阶梯、复合条件与 switch 组合起来，可以完成社团活动报名审核：读入学号、成绩、出勤率与志愿方向，先判断基本资格（成绩 ≥ 60 且出勤 ≥ 75），再用 switch 按方向输出分组，不合格时给出具体原因。",
                "程序结构分为三步：输入与合法性检查 → 资格判定 → 分组输出。把「为什么不合格」写清楚，比只输出「不通过」对初学者和用户都有价值，这也是业务程序与课堂练习题的重要差别。",
                "调试时建议按判定表逐行输入测试用例，尤其覆盖 60、75 等边界与非法选项，确认每条分支都至少走过一次。",
            ],
            "codes": [
                {
                    "cap": "例 4-9　activity_check.c：报名资格审核（C11）",
                    "src": r'''#include <stdio.h>

int main(void) {
    int score, attendance, group;
    char id[16];

    printf("学号：");
    if (scanf("%15s", id) != 1) return 1;
    printf("成绩(0-100) 出勤率(0-100)：");
    if (scanf("%d %d", &score, &attendance) != 2 ||
        score < 0 || score > 100 || attendance < 0 || attendance > 100) {
        printf("成绩或出勤率不在 0-100 范围内。\n");
        return 1;
    }
    if (score < 60) {
        printf("%s：成绩未及格，暂不能报名。\n", id);
        return 0;
    }
    if (attendance < 75) {
        printf("%s：出勤率不足 75%%，暂不能报名。\n", id);
        return 0;
    }
    printf("可选分组：1.技术组  2.宣传组  3.组织组\n请选择：");
    if (scanf("%d", &group) != 1) return 1;
    switch (group) {
        case 1:  printf("%s 通过审核，分配至技术组。\n", id); break;
        case 2:  printf("%s 通过审核，分配至宣传组。\n", id); break;
        case 3:  printf("%s 通过审核，分配至组织组。\n", id); break;
        default: printf("分组编号无效，报名未完成。\n"); break;
    }
    return 0;
}''',
                },
            ],
            "faq": [
                ("if 后面只跟一条语句，能不能不写花括号？", "语法上可以，但课程要求一律写花括号。日后在分支里多加一行语句却忘了补括号时，第二行会无条件执行，这类 bug 极难排查。"),
                ("switch 里能不能用 continue？", "continue 作用于循环而不是 switch，在 switch 中写 continue 会跳到外层循环的下一次迭代（若没有循环则编译报错）。跳出 switch 请用 break。"),
            ],
        },
    ],
    "errors_extra": [
        {
            "msg": "error: case label does not reduce to an integer constant",
            "cause": "case 后面写了变量、浮点数或区间表达式，例如 case score >= 60:。",
            "fix": "case 标签必须是整型常量或常量表达式；范围判断改用 if-else 阶梯。",
        },
        {
            "msg": "error: 'else' without a previous 'if'",
            "cause": "else 前面多了分号（if (a > 0); else ...），或 if 与 else 之间插入了其他语句。",
            "fix": "删掉 if 条件后的分号：分号会终止整条 if 语句，使 else 找不到配对的 if。",
        },
        {
            "msg": "输入 1 后程序同时执行了 case 1、case 2、case 3 的内容",
            "cause": "case 分支末尾漏写 break，发生了 switch 穿透。",
            "fix": "在每个不需要穿透的 case 末尾补 break;；只有刻意共享逻辑时才省略。",
        },
        {
            "msg": "warning: suggest braces around empty body in an 'if' statement [-Wempty-body]",
            "cause": "if 条件后直接跟了分号，形成空语句体，例如 if (score >= 60); printf(\"及格\");。",
            "fix": "去掉条件后的分号，把 printf 放进花括号：if (score >= 60) { printf(\"及格\\n\"); }。",
        },
    ],
    "exercises": {
        "concept": [
            "表达式 60 <= score <= 100 为什么永远为真？写出正确写法。",
            "switch (x) 中的 x 可以是 double 吗？case 后可以是变量吗？各说明理由。",
            "什么是悬空 else？C 语言按什么规则决定 else 与哪个 if 配对？",
            "若 1 && (x = 5) 执行后 x 的值是多少？若 0 && (x = 5) 呢？",
        ],
        "read": [
            "int a = 0; if (a = 1) printf(\"A\"); else printf(\"B\"); 输出什么？为什么？",
            "int x = 75; if (x >= 90) printf(\"优\"); else if (x >= 60) printf(\"及格\"); else printf(\"不及格\"); 输出什么？",
            "分析例 4-7 第一段代码：当 a=0、b=1 时输出什么？else 实际属于哪个 if？",
        ],
        "code": [
            {
                "q": "编写程序 bonus.c：输入成绩与是否参加竞赛(Y/N)，成绩 ≥ 85 或（成绩 ≥ 70 且参加竞赛）可获评优，输出「获评优 / 未获评优」，并校验输入范围。",
                "hint": "把文字条件直接翻译成 (score >= 85) || (score >= 70 && contest == 'Y')，注意 %c 前空格。",
                "ref": {
                    "cap": "参考代码　bonus.c（C11）",
                    "src": r'''#include <stdio.h>

int main(void) {
    int score, excellent;
    char contest;

    printf("成绩：");
    if (scanf("%d", &score) != 1 || score < 0 || score > 100) {
        printf("成绩无效。\n");
        return 1;
    }
    printf("是否参加竞赛(Y/N)：");
    if (scanf(" %c", &contest) != 1) return 1;

    excellent = (score >= 85) || (score >= 70 && (contest == 'Y' || contest == 'y'));
    printf("%s\n", excellent ? "获评优" : "未获评优");
    return 0;
}''',
                },
            },
            {
                "q": "编写程序 weekday.c：输入 1～7 表示星期，用 switch 输出「星期一」到「星期日」，非法输入用 default 提示。",
                "hint": "case 1 到 case 7 各带 break，default 兜底。",
                "ref": {
                    "cap": "参考代码　weekday.c（C11）",
                    "src": r'''#include <stdio.h>

int main(void) {
    int day;
    printf("请输入星期编号(1-7)：");
    if (scanf("%d", &day) != 1) {
        printf("输入无效。\n");
        return 1;
    }
    switch (day) {
        case 1:  printf("星期一\n"); break;
        case 2:  printf("星期二\n"); break;
        case 3:  printf("星期三\n"); break;
        case 4:  printf("星期四\n"); break;
        case 5:  printf("星期五\n"); break;
        case 6:  printf("星期六\n"); break;
        case 7:  printf("星期日\n"); break;
        default: printf("编号超出 1-7 范围。\n"); break;
    }
    return 0;
}''',
                },
            },
        ],
    },
    "ai_extra": [
        "问条件：把这句业务规则翻译成 C 条件表达式，并帮我列出边界测试用例：「成绩不低于 60 且出勤达到 75，或者竞赛获奖」。",
        "问排错：我的 switch 输入 2 却执行了 2、3、4 三个分支，帮我定位原因。",
        "问审查：检查我写的 if 阶梯是否存在条件重叠或遗漏，不要直接给答案。",
        "问变式：给我 4 道悬空 else /read 输出题，先只给题目。",
    ],
    "summary_points": [
        "复杂条件用 &&、||、! 组合并加括号；范围判断必须展开为两个比较，利用短路保护危险运算。",
        "if-else 阶梯处理范围与复合条件，条件按从高到低排列做到互斥完备；switch 处理等值常量并配 break 与 default。",
        "else 就近配对，统一加花括号即可消除悬空 else 歧义。",
        "?: 仅适合简单二选一；写完分支后用边界值表逐一测试每条路径。",
    ],
    "next": "第 5 章让程序具备「重复执行」能力：for、while、do-while 与循环控制。",
}

EXPAND[5] = {
    "goals_extra": {
        "知识": ["说出 for 三个表达式的执行时机及 while/do-while 的差别", "理解 break 与 continue 的区别以及嵌套循环的执行顺序"],
        "能力": ["用循环不变式设计正确的累加、计数与找最值算法", "用哨兵值或输入个数控制批量成绩统计，避免死循环"],
        "素养": ["为循环设置明确的终止条件与迭代上限", "用边界用例（0 条数据、1 条数据、全部不及格）验证循环程序"],
    },
    "map_extra": [
        ("第四组 · 三种循环", ["for（已知次数）", "while（先判后做）", "do-while（先做后判）", "循环三要素：初值/条件/更新"]),
        ("第五组 · 流程控制", ["break 跳出本层循环", "continue 跳到下一轮", "嵌套循环：外层走一步内层跑一遍", "goto 不推荐"]),
        ("第六组 · 正确性", ["死循环成因", "循环不变式", "哨兵值与计数控制", "空数据集保护"]),
    ],
    "sections": [
        {
            "h": "5.4 for 循环完全拆解：初值、条件、更新",
            "p": [
                "for 循环的标准形式是 for (初始化; 条件; 更新) { 循环体 }。执行顺序为：① 初始化只执行一次；② 判断条件，若为假立即结束循环；③ 执行循环体；④ 执行更新表达式；⑤ 回到步骤 ②。记住「先判断、后执行、末尾更新」，就知道循环体到底会跑几次。",
                "for 的三个表达式均可省略，但两个分号不能省：for (;;) 是无限循环，必须在循环体内用 break 退出。C99 起允许在初始化部分声明循环变量，如 for (int i = 0; i < 10; i++)，变量作用域仅限于该循环，能有效防止循环外误用。",
                "计数型循环优先选 for：循环次数已知（如 3 位成员、10 道习题、100 以内求和）时，初值、条件、更新集中在一行，一眼就能核对边界是 < n 还是 <= n。",
            ],
            "codes": [
                {
                    "cap": "例 5-4　for_sum.c：for 执行顺序与累加",
                    "src": r'''#include <stdio.h>

int main(void) {
    int sum = 0;
    /* 计算 1+2+...+10，i 从 1 到 10 共 10 次 */
    for (int i = 1; i <= 10; i++) {
        sum += i;
        printf("i=%d, sum=%d\n", i, sum);
    }
    printf("1 到 10 的和：%d\n", sum);
    return 0;
}''',
                },
            ],
            "table": {
                "cap": "表 5-1　常见循环区间与循环条件对照（i 为 int）",
                "head": ["目标区间", "初始化", "条件", "更新", "执行次数"],
                "rows": [
                    ["0 ～ n-1（数组下标常用）", "i = 0", "i < n", "i++", "n 次"],
                    ["1 ～ n", "i = 1", "i <= n", "i++", "n 次"],
                    ["n ～ 1（倒序）", "i = n", "i >= 1", "i--", "n 次"],
                    ["只取偶数 2 ～ 10", "i = 2", "i <= 10", "i += 2", "5 次"],
                ],
            },
            "tip": {
                "type": "warn",
                "title": "差一错误（Off-by-one）",
                "items": [
                    "数组长度为 n 时，合法下标是 0 到 n-1，循环条件必须写 i < n，写成 i <= n 会越界访问。",
                    "如果循环体里需要输出第 1～10 次，用 i = 1; i <= 10；如果需要处理 10 个元素的下标，用 i = 0; i < 10。",
                ],
            },
        },
        {
            "h": "5.5 while 与 do-while：先判断还是先执行",
            "p": [
                "while (条件) { 循环体 } 每轮都先判断条件，条件为真才执行循环体；如果一开始条件就为假，循环体一次也不执行。它适用于「次数事先不知道，由输入或计算结果决定」的场景，例如不断读数直到用户输入 -1。",
                "do { 循环体 } while (条件); 先执行循环体一次，再判断条件决定是否继续，因此循环体至少执行一次。注意 do-while 末尾的 while 后面必须写分号，这是与 while 语句最容易混淆的语法点。",
                "两者可以相互转换，但选择上遵循：已知次数用 for；条件驱动且可能 0 次用 while；必须先做一次再询问是否继续（如「菜单至少显示一次」）用 do-while。无论哪种，循环体内必须有让条件最终变假的更新，否则就是死循环。",
            ],
            "codes": [
                {
                    "cap": "例 5-5　while_do.c：两种循环对照（含 do-while 结尾分号）",
                    "src": r'''#include <stdio.h>

int main(void) {
    int n = 5, count = 0;
    while (n > 0) {
        printf("while: n=%d\n", n);
        n--;
        count++;
    }
    printf("while 执行 %d 次\n\n", count);

    n = 5;
    count = 0;
    do {
        printf("do-while: n=%d\n", n);
        n--;
        count++;
    } while (n > 0);          /* 注意这里的分号不能少 */
    printf("do-while 执行 %d 次\n", count);

    /* 条件初始为假时：while 执行 0 次，do-while 执行 1 次 */
    int m = 0;
    while (m > 0) { printf("不会输出\n"); }
    do { printf("do-while 至少执行一次\n"); } while (m > 0);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "key",
                "title": "循环三要素自检",
                "items": [
                    "初值：循环变量在计算前是否已正确初始化？",
                    "条件：终止条件表达的是「继续」还是「结束」？while (n > 0) 表示 n>0 时继续。",
                    "更新：每轮是否让状态向终止条件靠近？例如 n-- 或 scanf 读入新值。",
                ],
            },
        },
        {
            "h": "5.6 break 与 continue：控制单轮与整层循环",
            "p": [
                "break 立即结束「当前这一层」循环或 switch，跳到循环之后的第一条语句；continue 只跳过本轮循环体中剩余的语句，直接执行更新表达式并进入下一轮判断。二者都只影响最内层的控制结构，嵌套循环里想跳出外层需要额外标志或函数返回。",
                "典型用法：break 用于「找到即停」或哨兵终止（如读到 -1 立即结束录入）；continue 用于「跳过不合格数据」（如跳过负数、跳过缺勤记录），统计符合条件的样本。",
                "课程不推荐使用 goto：它虽然能一次性跳出多层循环，但会破坏结构化控制流，使程序执行路径难以追踪；确实需要提前退出时，把逻辑封装成函数并用 return 更清晰。",
            ],
            "codes": [
                {
                    "cap": "例 5-6　break_continue.c：统计 0～9 中的偶数之和（跳过奇数、遇 8 停止）",
                    "src": r'''#include <stdio.h>

int main(void) {
    int sum = 0;
    for (int i = 0; i < 10; i++) {
        if (i == 8) {
            break;                 /* 直接结束整个循环 */
        }
        if (i % 2 != 0) {
            continue;              /* 跳过本轮剩余语句，进入下一次 i++ */
        }
        sum += i;
        printf("累加 %d，当前和 %d\n", i, sum);
    }
    printf("最终和：%d\n", sum);     /* 0+2+4+6 = 12 */
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "for 循环中的 continue 会执行更新表达式",
                "items": [
                    "在 for 中 continue 跳到 i++ 再判断条件，不会卡死；在 while 中若把 i++ 写在循环体末尾，continue 会跳过 i++，极易造成死循环。",
                    "因此 while 循环里使用 continue 时，务必先完成更新再 continue，或改用 for。",
                ],
            },
        },
        {
            "h": "5.7 循环嵌套与经典图形：外层管行、内层管列",
            "p": [
                "循环体内再包含循环称为嵌套循环。执行规律是：外层循环每走一步，内层循环要从头到尾完整跑完一遍。因此总执行次数等于外层次数乘以内层次数，例如 9×9 乘法表需要处理 81 个格子。",
                "写二维图形或表格时，习惯用外层变量 i 控制行、内层变量 j 控制列。内层循环的条件常依赖 i，例如打印下三角乘法表时写 j <= i，这样第 i 行只输出 i 列。",
                "嵌套层级建议不超过两层；若达到三层，应停下来重新审视算法，往往可以通过一维化或引入函数简化。",
            ],
            "codes": [
                {
                    "cap": "例 5-7　mult_table.c：下三角九九乘法表",
                    "src": r'''#include <stdio.h>

int main(void) {
    for (int i = 1; i <= 9; i++) {
        for (int j = 1; j <= i; j++) {
            printf("%d×%d=%-2d  ", j, i, i * j);
        }
        printf("\n");     /* 内层结束后换行，开始新的一行 */
    }
    return 0;
}''',
                },
            ],
        },
        {
            "h": "5.8 死循环识别与循环不变式",
            "p": [
                "死循环指终止条件永远无法满足的循环，常见三种成因：① 忘了更新循环变量（while (n > 0) 里没有 n--）；② 更新方向反了（条件 n > 0 却写 n++）；③ 输入失败后变量没变，循环反复读同一处错误数据。",
                "「循环不变式」是验证循环正确性的有力工具：在每轮循环开始时都为真的陈述。例如累加求和时，「sum 等于已处理前 i-1 项之和」是不变式；循环结束时结合终止条件 i > n，就能推出 sum 恰好是全部 n 项之和。写复杂循环前先用一句话说清不变式，能显著减少边界错误。",
                "调试死循环时不必盲目等待：在循环体内临时加 printf 打印关键变量，观察它是否朝终止条件变化；在 IDE 里也可设断点并单步执行。运行终端中按 Ctrl+C 可强制中止失控程序。",
            ],
            "codes": [
                {
                    "cap": "例 5-8　safe_sum.c：带输入校验的累加（不变式：sum 为已读数据之和，count 为已读条数）",
                    "src": r'''#include <stdio.h>

int main(void) {
    double score, sum = 0.0;
    int count = 0;
    int ch;

    printf("逐项输入成绩，输入 -1 结束：\n");
    while (1) {
        printf("第 %d 项：", count + 1);
        if (scanf("%lf", &score) != 1) {
            while ((ch = getchar()) != '\n' && ch != EOF) { }
            printf("输入无效，请重新输入。\n");
            continue;
        }
        if (score == -1.0) {
            break;
        }
        if (score < 0 || score > 100) {
            printf("成绩须在 0-100 之间。\n");
            continue;
        }
        sum += score;
        count++;
    }
    if (count == 0) {
        printf("没有有效成绩，无法计算平均值。\n");
    } else {
        printf("共 %d 项，总和 %.2f，平均 %.2f\n", count, sum, sum / count);
    }
    return 0;
}''',
                },
            ],
            "faq": [
                ("while (1) 是不是坏习惯？", "不是。配合明确的 break 出口（哨兵值、用户选择退出）时，while (1) 让「多处提前退出」写起来更清晰；只要保证每条路径最终都能走到 break，就不是死循环。"),
                ("为什么循环结束后 i 的值常常比想象中大 1？", "因为判断条件失败那一次也会执行条件比较：for (int i=0; i<5; i++) 结束时 i 为 5，正好是数组长度，而非最后一个下标 4。"),
            ],
        },
        {
            "h": "5.9 循环实战：批量成绩统计与及格率",
            "p": [
                "把计数、累加、找最值与输入校验组合起来，就能交付贯穿项目中的「批量成绩统计器」：先读入人数 n（n > 0），再逐个读取成绩，同时维护总分、最高分、最低分与及格人数，最后计算平均分与及格率。",
                "找最值的初始化是关键：不要把 max 初始化为 0（若所有成绩都是负数就错），推荐把第一个读入的数据同时赋给 max 和 min，再与后续数据比较；或者用 float.h 中的 DBL_MAX / -DBL_MAX。",
                "程序要覆盖三类边界用例：n = 1（只有一条数据）、全部不及格（及格率为 0）、全部同分（最高最低相等），确保统计逻辑没有隐含假设。",
            ],
            "codes": [
                {
                    "cap": "例 5-9　score_stats.c：批量成绩统计（C11）",
                    "src": r'''#include <stdio.h>

int main(void) {
    int n, pass = 0;
    double score, sum = 0.0, max_s, min_s, avg, pass_rate;

    printf("成员人数：");
    if (scanf("%d", &n) != 1 || n <= 0) {
        printf("人数必须是正整数。\n");
        return 1;
    }
    for (int i = 1; i <= n; i++) {
        printf("第 %d 位成绩(0-100)：", i);
        if (scanf("%lf", &score) != 1 || score < 0 || score > 100) {
            printf("成绩输入无效。\n");
            return 1;
        }
        sum += score;
        if (i == 1) { max_s = min_s = score; }
        else {
            if (score > max_s) max_s = score;
            if (score < min_s) min_s = score;
        }
        if (score >= 60) pass++;
    }
    avg = sum / n;
    pass_rate = (double)pass / n * 100.0;
    printf("\n平均分：%.2f，最高：%.1f，最低：%.1f\n", avg, max_s, min_s);
    printf("及格 %d/%d 人，及格率：%.1f%%\n", pass, n, pass_rate);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "key",
                "title": "写循环统计程序的四条经验",
                "items": [
                    "先确定「循环几次」或「何时结束」，再决定用 for 还是 while。",
                    "累加器 sum 用 double，计数器 pass 用 int，百分比计算时务必把分子转成 double。",
                    "找最值用首项初始化，避免依赖某个猜测的「足够小 / 足够大」的初始值。",
                    "输入失败立即处理，绝不带着未初始化变量继续循环。",
                ],
            },
        },
    ],
    "errors_extra": [
        {
            "msg": "程序一直循环打印同一行、无法结束",
            "cause": "while 循环中漏写更新语句（如 n--），或 continue 跳过了位于循环体末尾的更新语句。",
            "fix": "检查循环三要素；while 中用 continue 前先更新变量，或改用 for 把更新写在表达式 3。",
        },
        {
            "msg": "error: expected ';' after 'while' condition / do-while 报错",
            "cause": "do { ... } while (条件) 末尾漏了分号。",
            "fix": "写成 do { ... } while (条件); ，注意 do-while 的 while 后有分号，普通 while 的条件后没有分号。",
        },
        {
            "msg": "统计结果平均分恒为 0 或出现垃圾值",
            "cause": "累加器 sum 未初始化，或在循环体内被重复写为 sum = score 而非 sum += score。",
            "fix": "循环前 double sum = 0.0;，循环内使用 sum += score;。",
        },
        {
            "msg": "数组遍历时最后一项读出随机值甚至程序崩溃",
            "cause": "循环条件写成 i <= n 而数组长度只有 n，造成越界访问。",
            "fix": "下标从 0 开始时条件用 i < n；访问前先确认 0 <= i && i < n。",
        },
    ],
    "exercises": {
        "concept": [
            "for (int i = 0; i < 10; i++) 与 for (int i = 1; i <= 10; i++) 各执行几次？i 的最终值分别是多少？",
            "break 与 continue 有什么本质区别？在 while 循环中使用 continue 时最容易引发什么问题？",
            "do-while 与 while 在条件初始为假时有何不同？各举一个适合它的业务场景。",
            "什么是循环不变式？以「求 1 到 n 的乘积」为例写出一条不变式。",
        ],
        "read": [
            "写出输出：for (int i = 1; i <= 5; i++) { if (i % 2 == 0) continue; printf(\"%d \", i); }",
            "写出输出：int s = 0; for (int i = 1; i < 10; i++) { if (i == 5) break; s += i; } printf(\"%d\", s);",
            "下面代码会不会死循环？说明原因：int i = 10; while (i > 0) { if (i % 2 == 0) continue; i--; }",
        ],
        "code": [
            {
                "q": "编写程序 sum_odd.c：用 for 循环计算 1～100 中所有奇数的和与偶数的和，分别输出。",
                "hint": "可用 if (i % 2) 判断奇数；两个累加器分别初始化为 0。",
                "ref": {
                    "cap": "参考代码　sum_odd.c（C11）",
                    "src": r'''#include <stdio.h>

int main(void) {
    int odd_sum = 0, even_sum = 0;
    for (int i = 1; i <= 100; i++) {
        if (i % 2 != 0) {
            odd_sum += i;
        } else {
            even_sum += i;
        }
    }
    printf("奇数和：%d，偶数和：%d\n", odd_sum, even_sum);
    return 0;
}''',
                },
            },
            {
                "q": "编写程序 pyramid.c：输入行数 n（1～9），输出 n 行由星号组成的等腰三角形（第 i 行有 2*i-1 个星号，前置 n-i 个空格）。",
                "hint": "外层控制行 i，内层分两段：先打印空格，再打印星号，最后换行。",
                "ref": {
                    "cap": "参考代码　pyramid.c（C11）",
                    "src": r'''#include <stdio.h>

int main(void) {
    int n;
    printf("行数(1-9)：");
    if (scanf("%d", &n) != 1 || n < 1 || n > 9) return 1;
    for (int i = 1; i <= n; i++) {
        for (int sp = 1; sp <= n - i; sp++) {
            printf(" ");
        }
        for (int st = 1; st <= 2 * i - 1; st++) {
            printf("*");
        }
        printf("\n");
    }
    return 0;
}''',
                },
            },
        ],
    },
    "ai_extra": [
        "问设计：我要统计不限人数的成绩（输入 -1 结束），该用 for 还是 while？帮我列出循环三要素。",
        "问排错：我的 while 循环一直不停，帮我检查更新语句和 continue 的位置，先不要改代码。",
        "问验证：给我这个批量统计程序的 5 组边界测试用例，包括 0 条、1 条和全同分情况。",
        "问优化：如何用循环不变式解释我这段累加代码为什么在边界上可能少算一项？",
    ],
    "summary_points": [
        "for 适合已知次数，while 适合条件驱动，do-while 保证至少执行一次；三者都需初值、条件、更新三要素。",
        "break 结束本层循环，continue 跳过本轮；while 中 continue 前务必先更新循环变量。",
        "嵌套循环遵循「外层走一步、内层跑一遍」，用 i 控行、j 控列组织二维输出。",
        "用循环不变式与边界用例（0 项、1 项、临界值）检验统计类程序的正确性。",
    ],
    "next": "第 6 章把单个变量扩展为批量数据：数组、排序算法与字符串安全处理。",
}

EXPAND[6] = {
    "goals_extra": {
        "知识": ["说明数组在内存中的连续存储特点与 sizeof 求元素个数的方法", "解释字符串结尾 '\\0' 的作用及 strlen 与 sizeof 的区别"],
        "能力": ["实现求最值、逆序、冒泡排序与顺序查找等基础数组算法", "使用 strncpy、snprintf 与宽度限制处理字符串，避免缓冲区溢出"],
        "素养": ["为所有数组访问建立下标边界意识", "优先选用带长度限制的安全库函数，不用 gets 与无界 strcpy"],
    },
    "map_extra": [
        ("第四组 · 一维数组", ["声明与初始化", "下标 0～n-1", "连续内存与地址", "sizeof 求长度"]),
        ("第五组 · 典型算法", ["遍历与累加", "求最值", "逆序与冒泡排序", "顺序查找 / 二分查找"]),
        ("第六组 · 二维数组", ["int a[行][列]", "行优先存储", "双重循环遍历", "矩阵转置"]),
        ("第七组 · 字符串安全", ["'\\0' 结束符", "strlen 与 sizeof", "scanf %19s / fgets", "strncpy / snprintf"]),
    ],
    "sections": [
        {
            "h": "6.4 一维数组：把一批同类型数据排成一排",
            "p": [
                "数组是一组「类型相同、在内存中连续存放」的数据集合。声明形式如 int scores[5];，方括号里的 5 必须是编译期常量（C99 允许变长数组 VLA，但可移植代码建议用宏或 const 容量配合动态分配）。5 个元素下标为 0、1、2、3、4，不存在 scores[5]。",
                "初始化可在声明时用花括号给出初值：int scores[5] = {88, 92, 76, 85, 90}; 若初值少于元素个数，其余自动补 0；若写 int scores[] = {88, 92};，编译器按初值个数自动推算长度为 2。",
                "数组名在多数表达式中代表「首元素的地址」，因此 scanf(\"%d\", &scores[i]) 需要 &（取单个元素的地址），而读取字符串到 char 数组时数组名本身已是地址。数组占内存总字节数可用 sizeof(scores) 得到，元素个数为 sizeof(scores) / sizeof(scores[0])。",
            ],
            "codes": [
                {
                    "cap": "例 6-4　array_basic.c：声明、初始化、遍历与 sizeof",
                    "src": r'''#include <stdio.h>

#define N 5

int main(void) {
    int scores[N] = {88, 92, 76, 85, 90};
    int sum = 0;
    size_t len = sizeof(scores) / sizeof(scores[0]);

    for (size_t i = 0; i < len; i++) {
        printf("scores[%zu] = %d\n", i, scores[i]);
        sum += scores[i];
    }
    printf("共 %zu 项，总字节 %zu，平均 %.2f\n",
           len, sizeof(scores), (double)sum / len);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "C 不检查数组越界",
                "items": [
                    "访问 scores[5] 或 scores[-1] 时，编译器通常不报错，程序可能读写相邻内存，造成数据损坏或随机崩溃（未定义行为）。",
                    "所有下标访问前都要确认 0 <= i < 数组长度；遍历一律用 i < len，不用 i <= len。",
                    "数组长度改变时，把容量写成 #define N 并统一用 sizeof 推算，避免多处硬编码不同步。",
                ],
            },
        },
        {
            "h": "6.5 数组基础算法：最值、逆序、冒泡排序与查找",
            "p": [
                "数组最常见的操作是遍历：从头到尾逐个访问元素，完成累加、统计、批量修改。求最大值时把 max 初始化为 a[0]（或首项读入时同步赋值），再从 i = 1 开始逐个比较，避免初始值选得不当。",
                "冒泡排序的思路是「相邻两两比较，大的往后冒」：进行 n-1 轮，第 k 轮把当前剩余部分的最大值移动到末尾；若某一轮没有发生交换，说明已经有序，可提前 break 优化。它的时间复杂度为 O(n²)，适合初学理解算法，大数据量应改用标准库 qsort。",
                "顺序查找逐个比对，简单但平均要查 n/2 次；二分查找要求数据已有序，每次取中间比较，把范围减半，复杂度 O(log n)。零基础阶段先把顺序查找写对，再挑战二分查找的左右边界。",
            ],
            "table": {
                "cap": "表 6-1　数组常用算法对比",
                "head": ["算法", "前提条件", "核心思想", "时间复杂度"],
                "rows": [
                    ["求最值", "数组非空", "以首项为初始最值，逐个比较更新", "O(n)"],
                    ["逆序存放", "已知长度 n", "双指针 i=0、j=n-1 交换后向中间靠拢", "O(n)"],
                    ["冒泡排序", "可随机访问", "相邻比较交换，每轮固定一个最大值", "O(n²)"],
                    ["顺序查找", "无", "从头到尾逐个比对", "O(n)"],
                    ["二分查找", "必须已排序", "取中间值比较，折半缩小范围", "O(log n)"],
                ],
            },
            "codes": [
                {
                    "cap": "例 6-5　bubble.c：冒泡排序 + 求最值 + 顺序查找",
                    "src": r'''#include <stdio.h>

#define N 5

int main(void) {
    int a[N] = {88, 92, 76, 85, 90};
    int max = a[0], min = a[0], target = 85, pos = -1;

    for (int i = 1; i < N; i++) {
        if (a[i] > max) max = a[i];
        if (a[i] < min) min = a[i];
    }
    /* 冒泡排序（升序） */
    for (int i = 0; i < N - 1; i++) {
        int swapped = 0;
        for (int j = 0; j < N - 1 - i; j++) {
            if (a[j] > a[j + 1]) {
                int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
                swapped = 1;
            }
        }
        if (!swapped) break;      /* 本轮无交换，已有序 */
    }
    for (int i = 0; i < N; i++) {
        printf("%d ", a[i]);
        if (a[i] == target) pos = i;
    }
    printf("\n最高 %d，最低 %d，%d 在排序后下标 %d\n", max, min, target, pos);
    return 0;
}''',
                },
            ],
        },
        {
            "h": "6.6 二维数组：行与列的双重循环",
            "p": [
                "二维数组声明如 int matrix[3][4];，表示 3 行 4 列共 12 个 int，下标范围分别是行 0～2、列 0～3。C 按「行优先」顺序在内存中连续存放：先放第 0 行的 4 个元素，再放第 1 行，依此类推。",
                "遍历二维数组通常用双重循环：外层 i 遍历行，内层 j 遍历列，访问 matrix[i][j]。初始化可按行分组：int m[2][3] = {{1,2,3},{4,5,6}}; 省略内层花括号时按行优先依次填充，未给初值的元素补 0。",
                "二维数组作函数参数时，列数必须明确写出（如 void print(int a[][4], int rows)），因为编译器需要知道每行跨越多少个元素才能算出 a[i][j] 的地址；行数则可省略并另传参数。",
            ],
            "codes": [
                {
                    "cap": "例 6-6　matrix.c：3×3 矩阵转置",
                    "src": r'''#include <stdio.h>

#define R 3
#define C 3

int main(void) {
    int a[R][C] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
    int b[C][R];

    for (int i = 0; i < R; i++) {
        for (int j = 0; j < C; j++) {
            b[j][i] = a[i][j];       /* 行列下标互换 */
        }
    }
    for (int i = 0; i < C; i++) {
        for (int j = 0; j < R; j++) {
            printf("%4d", b[i][j]);
        }
        printf("\n");
    }
    return 0;
}''',
                },
            ],
        },
        {
            "h": "6.7 字符串的本质：字符数组与 '\\0' 结束符",
            "p": [
                "C 语言没有字符串基本类型。字符串是「以空字符 '\\0' 结尾的字符数组」，'\\0' 的 ASCII 值为 0，它标志着字符串结束。因此存 19 个字符需要 char name[20]，最后一个位置留给 '\\0'；若忘记结尾符，strlen、printf(\"%s\") 会一直往后读内存直到碰巧遇到 0，造成越界与乱码。",
                "三种常见初始化：char s1[6] = \"Hello\";（编译器自动加 '\\0'，长度 6）；char s2[] = \"Hello\";（自动推算长度 6）；char s3[6] = {'H','e','l','l','o','\\0'};（逐字符初始化必须自己写 '\\0'）。写成 char s[5] = \"Hello\"; 虽然某些编译器允许但不追加 '\\0'，不是合法 C 字符串。",
                "sizeof(s) 给出数组总容量（含 '\\0'），strlen(s) 给出 '\\0' 之前的实际字符数（不含 '\\0'），需要 #include <string.h>。例如 char s[20] = \"C\"; 时 sizeof(s) 为 20，strlen(s) 为 1。",
            ],
            "codes": [
                {
                    "cap": "例 6-7　string_basic.c：strlen 与 sizeof 的区别",
                    "src": r'''#include <stdio.h>
#include <string.h>

int main(void) {
    char name[20] = "李明";   /* UTF-8 下每个汉字占 3 字节，另留 '\\0' */
    char code[] = "C11";
    printf("name: sizeof=%zu, strlen=%zu\n", sizeof(name), strlen(name));
    printf("code: sizeof=%zu, strlen=%zu\n", sizeof(code), strlen(code));
    printf("首字符：%c，结束符：%d\n", name[0], name[strlen(name)]);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "字符串输入的两条底线",
                "items": [
                    "绝不使用 gets()：它无法限制长度，早已从 C11 标准中移除，是最著名的缓冲区溢出漏洞来源。",
                    "用 scanf(\"%19s\", name) 限制最多 19 字符；需要读入含空格的整行时用 fgets(name, sizeof(name), stdin)，并手动去掉末尾换行。",
                ],
            },
        },
        {
            "h": "6.8 string.h 常用函数与安全边界",
            "p": [
                "string.h 提供字符串长度、复制、拼接、比较与查找函数。strlen 返回长度；strcmp(s1, s2) 相等返回 0，s1 字典序小返回负值，大返回正值——注意「相等返回 0」与直觉相反，if (strcmp(a, b) == 0) 才表示相同。",
                "strcpy(dest, src) 不检查 dest 容量，只有确保 dest 足够大时才能用；更安全的做法是 strncpy(dest, src, sizeof(dest) - 1) 再手动置 dest[sizeof(dest)-1] = '\\0'；拼接字符串优先用 snprintf(dest, sizeof(dest), \"%s%s\", a, b)，它保证不会越界并自动补 '\\0'。",
                "strncmp(s1, s2, n) 只比较前 n 个字符，适合前缀判断；strcmp 比较的是字符编码，对中文 UTF-8 字符串只能做「是否完全相同」的判断，不能用于按拼音排序。",
            ],
            "table": {
                "cap": "表 6-2　string.h 常用函数与安全替代",
                "head": ["函数", "作用", "安全提示"],
                "rows": [
                    ["strlen(s)", "求 '\\0' 前字符数", "返回 size_t，不含 '\\0'"],
                    ["strcmp(a, b)", "逐个比较字符", "相等返回 0；不可用 a == b 比较内容"],
                    ["strncmp(a, b, n)", "比较前 n 个字符", "适合前缀匹配"],
                    ["strcpy(d, s)", "复制字符串", "不检查容量，课程改用 strncpy"],
                    ["strncpy(d, s, k)", "最多复制 k 字符", "须手动补 '\\0'"],
                    ["strcat(d, s)", "拼接字符串", "不检查容量，改用 snprintf"],
                    ["snprintf(d, n, fmt, ...)", "格式化写入 n 字节", "自动补 '\\0'，推荐"],
                ],
            },
            "codes": [
                {
                    "cap": "例 6-8　string_safe.c：安全复制、比较与拼接",
                    "src": r'''#include <stdio.h>
#include <string.h>

int main(void) {
    char first[20] = "李小明";
    char copy[20];
    char full[40];

    if (strcmp(first, "李小明") == 0) {
        printf("姓名匹配成功\n");
    }
    strncpy(copy, first, sizeof(copy) - 1);
    copy[sizeof(copy) - 1] = '\0';          /* 确保以 '\\0' 结尾 */
    printf("安全复制：%s\n", copy);

    snprintf(full, sizeof(full), "%s_%s", first, "20260101");
    printf("安全拼接：%s（长度 %zu）\n", full, strlen(full));
    return 0;
}''',
                },
            ],
            "faq": [
                ("为什么不能写 if (name == \"李小明\")？", "数组名 name 是地址，字符串字面量 \"李小明\" 也是地址，== 比较的是两段内存的首地址是否相同，而不是内容是否一致。比较字符串内容必须用 strcmp。"),
                ("用 fgets 读姓名时为什么输出多了一空行？", "fgets 会把行尾的 '\\n' 一起读进数组。可用 name[strcspn(name, \"\\n\")] = '\\0'; 去掉末尾换行，需要 string.h。"),
            ],
        },
        {
            "h": "6.9 数组实战：成绩排序与姓名精确匹配",
            "p": [
                "把一维数组、冒泡排序与字符串比较结合，可以实现社团成绩榜：定义固定容量的姓名数组与成绩数组（两个数组下标一一对应），循环录入 n 位成员，按成绩降序排序时「交换成绩的同时必须交换对应姓名」，否则姓名与成绩会错配——这是双数组并行维护最常见的错误。",
                "排序完成后提供姓名查询：读入目标姓名，用 strcmp 逐个比对并输出对应成绩与名次；若未找到则给出明确提示。",
                "该程序是第 10 章「用结构体把姓名与成绩捆绑为一个整体」的直接前置：你会亲身体会到，当数据项变多时并行数组容易失配，而结构体能把同一实体的字段安全打包。",
            ],
            "codes": [
                {
                    "cap": "例 6-9　rank_board.c：成绩降序榜与姓名查询（C11）",
                    "src": r'''#include <stdio.h>
#include <string.h>

#define MAX_N 5
#define NAME_LEN 20

int main(void) {
    char names[MAX_N][NAME_LEN];
    double scores[MAX_N];
    char query[NAME_LEN];
    int n, found = -1;

    printf("录入人数(1-%d)：", MAX_N);
    if (scanf("%d", &n) != 1 || n < 1 || n > MAX_N) return 1;

    for (int i = 0; i < n; i++) {
        printf("第 %d 位姓名与成绩：", i + 1);
        if (scanf("%19s %lf", names[i], &scores[i]) != 2) {
            printf("输入格式错误。\n");
            return 1;
        }
    }
    /* 按成绩降序冒泡：交换成绩时必须同步交换姓名 */
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (scores[j] < scores[j + 1]) {
                double ts = scores[j]; scores[j] = scores[j + 1]; scores[j + 1] = ts;
                char tn[NAME_LEN];
                strcpy(tn, names[j]);
                strcpy(names[j], names[j + 1]);
                strcpy(names[j + 1], tn);
            }
        }
    }
    printf("\n=== 成绩榜 ===\n");
    for (int i = 0; i < n; i++) {
        printf("第 %d 名：%-12s %.1f\n", i + 1, names[i], scores[i]);
    }
    printf("查询姓名：");
    if (scanf("%19s", query) != 1) return 1;
    for (int i = 0; i < n; i++) {
        if (strcmp(names[i], query) == 0) { found = i; break; }
    }
    if (found >= 0) {
        printf("%s：第 %d 名，%.1f 分\n", query, found + 1, scores[found]);
    } else {
        printf("未找到成员 %s\n", query);
    }
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "note",
                "title": "为什么这里 strcpy 可以接受",
                "items": [
                    "names 各元素固定 20 字节，源与目标容量完全相同且内容均来自 %19s，故不会溢出；更通用写法可用 strncpy 或交换指针数组。",
                    "第 9 章学习指针后，可通过交换「指向姓名的指针」避免逐字符复制；第 10 章用结构体一次交换整条记录。",
                ],
            },
        },
    ],
    "errors_extra": [
        {
            "msg": "运行时崩溃或出现「烫烫烫」乱码",
            "cause": "字符数组缺少结尾 '\\0'，或 scanf(\"%s\", name) 输入超长导致写越界。",
            "fix": "保证数组容量至少比最大字符数多 1；用 %19s 限宽；逐字符初始化时显式补 '\\0'。",
        },
        {
            "msg": "warning: comparison with string literal results in unspecified behavior [-Waddress]",
            "cause": "用 if (name == \"Tom\") 比较字符串内容，实际比较的是地址。",
            "fix": "改为 if (strcmp(name, \"Tom\") == 0)，并包含 <string.h>。",
        },
        {
            "msg": "error: array type has incomplete element type / 函数参数写 void f(int a[][])",
            "cause": "二维数组作参数时省略了列数，编译器无法计算元素地址偏移。",
            "fix": "写明列数：void f(int a[][4], int rows)；或用一维指针加行列下标自行计算。",
        },
        {
            "msg": "排序后姓名和成绩对不上号",
            "cause": "用两个并行数组存储同一实体，只交换了成绩数组却忘了同步交换姓名数组。",
            "fix": "任何交换操作必须同时交换两个数组的同一位置；更推荐第 10 章改用结构体数组。",
        },
    ],
    "exercises": {
        "concept": [
            "int a[5] = {1,2}; 中 a[2]、a[3]、a[4] 的值是多少？为什么？",
            "char s[20] = \"C\"; 的 sizeof(s) 与 strlen(s) 分别是多少？'\\0' 位于哪个下标？",
            "为什么不能用 gets() 与 strcpy() 处理未知长度的输入？给出各自的安全替代。",
            "二维数组 int m[3][4] 占多少字节？元素 m[2][3] 前面共存放了多少个 int？",
        ],
        "read": [
            "写出输出：int a[4] = {10,20,30,40}; for (int i=3; i>=0; i--) printf(\"%d \", a[i]);",
            "写出输出：char s[10] = \"abc\"; printf(\"%zu %zu\\n\", sizeof(s), strlen(s));",
            "写出输出：printf(\"%d\\n\", strcmp(\"abc\", \"abd\") < 0 ? 1 : 0); 并解释 strcmp 的返回值约定。",
        ],
        "code": [
            {
                "q": "编写程序 array_reverse.c：从键盘读入 5 个整数存入数组，逆序存放后输出原数组与逆序结果。",
                "hint": "双指针法：i=0、j=4，交换 a[i] 与 a[j] 后 i++、j--，循环条件 i < j。",
                "ref": {
                    "cap": "参考代码　array_reverse.c（C11）",
                    "src": r'''#include <stdio.h>
#define N 5

int main(void) {
    int a[N];
    for (int i = 0; i < N; i++) {
        printf("第 %d 个整数：", i + 1);
        if (scanf("%d", &a[i]) != 1) return 1;
    }
    for (int i = 0, j = N - 1; i < j; i++, j--) {
        int t = a[i]; a[i] = a[j]; a[j] = t;
    }
    for (int i = 0; i < N; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}''',
                },
            },
            {
                "q": "编写程序 name_check.c：读入姓名（≤19 字符），用 fgets 读取含空格的整行并去掉末尾换行，统计字符个数并与 \"admin\" 比较是否相同。",
                "hint": "fgets(name, sizeof(name), stdin); name[strcspn(name, \"\\n\")] = '\\0'; 需 string.h。",
                "ref": {
                    "cap": "参考代码　name_check.c（C11）",
                    "src": r'''#include <stdio.h>
#include <string.h>

int main(void) {
    char name[20];
    printf("请输入姓名（可含空格）：");
    if (fgets(name, sizeof(name), stdin) == NULL) return 1;
    name[strcspn(name, "\n")] = '\0';

    printf("字符数：%zu\n", strlen(name));
    printf("与 admin 相同吗？%s\n",
           strcmp(name, "admin") == 0 ? "是" : "否");
    return 0;
}''',
                },
            },
        ],
    },
    "ai_extra": [
        "问算法：帮我把冒泡排序的每一轮交换过程画成文字表格，先不要给代码。",
        "问安全：检查这段字符串处理代码有没有缺少 '\\0'、越界或用 gets 的风险。",
        "问辨析：sizeof(name) 和 strlen(name) 在什么情况下相等？举一个不相等的例子。",
        "问变式：给我 3 道二维数组下标与内存布局的练习题，附答案。",
    ],
    "summary_points": [
        "数组连续存储、下标从 0 到 n-1，C 不检查越界；长度用 sizeof(a)/sizeof(a[0]) 推算。",
        "求最值、逆序、冒泡排序、顺序查找是数组四大基础算法，交换并行数组元素时必须同步。",
        "字符串以 '\\0' 结尾；比较内容用 strcmp，禁止 gets 与无界 strcpy，优先 %19s、fgets、strncpy、snprintf。",
        "二维数组按行优先存储，作函数参数时列数不可省略。",
    ],
    "next": "第 7 章把重复代码收拢为函数：参数传递、返回值、递归与模块化设计。",
}
