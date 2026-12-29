# -*- coding: utf-8 -*-
"""《C程序设计》12 章 72 学时 8 段式教材内容数据（构建器读取，正文逐字入站）。"""

COURSE = {
    "title": "C程序设计",
    "subtitle": "高职 · 零基础 · 项目任务驱动 · 72 学时",
    "hours": 72,
    "chapters": 12,
    "tasks": 26,
    "brand": "C",
    "project": "青蓝社团成绩与活动管理平台（控制台版）",
    "ide": "Dev-C++ / VS Code + MinGW-w64（GCC）",
    "ai": "Qoder CN（编码期副驾驶）+ DeepSeek（答疑期老师）",
    "compiler": "GCC 13.x · C11 标准（MinGW-w64）",
    "modules": [
        {"idx": 1, "name": "模块一 · 启航：C 语言与开发环境", "short": "启航：环境与工具", "chapters": [1], "hours": 4, "tasks": 4},
        {"idx": 2, "name": "模块二 · 数据与输入输出", "short": "数据与输入输出", "chapters": [2, 3], "hours": 12, "tasks": 10},
        {"idx": 3, "name": "模块三 · 程序流程控制", "short": "流程控制", "chapters": [4, 5], "hours": 14, "tasks": 12},
        {"idx": 4, "name": "模块四 · 数组与字符串", "short": "数组与字符串", "chapters": [6], "hours": 8, "tasks": 7},
        {"idx": 5, "name": "模块五 · 函数与模块化", "short": "函数与模块化", "chapters": [7, 8], "hours": 12, "tasks": 9},
        {"idx": 6, "name": "模块六 · 指针与复杂类型", "short": "指针与复杂类型", "chapters": [9, 10], "hours": 14, "tasks": 10},
        {"idx": 7, "name": "模块七 · 文件与程序调试", "short": "文件与调试", "chapters": [11], "hours": 4, "tasks": 4},
        {"idx": 8, "name": "模块八 · 综合实战与验收", "short": "综合实战", "chapters": [12], "hours": 4, "tasks": 4},
    ],
}

CHAPTERS = [
    {
        "n": 1, "title": "走进 C 语言与开发环境", "hours": 4, "tasks": 4, "module": 1,
        "badge": "8 段式统一体例 ｜ 模块一 · 启航：C 语言与开发环境",
        "goals": {
            "知识": ["说出 C 语言的发展脉络与适用领域", "识别 C 程序的基本结构：预处理、main 函数、语句与返回", "理解源程序→编译→目标文件→链接→可执行文件的构建链"],
            "能力": ["在 Dev-C++ 或 VS Code + MinGW-w64 中完成编辑、编译、运行", "用 printf 输出一行中文与格式化文本", "按规范命名、保存工程并排查编译错误"],
            "素养": ["养成先读报错行号、再改代码的严谨习惯", "遵守路径不含中文与空格的工程约定", "建立用 AI 辅助但不照搬代码的责任意识"],
        },
        "ticket": "青蓝社团需要一套成绩与活动管理平台，第一期先让控制台能打印一份「社团成员欢迎卡」。本节要求用最简短的 C 程序输出社团名、学期与口号，并把源文件保存为 welcome.c，编译生成可执行文件，截图留档作为本课程第 1 个通关凭证。",
        "knowledge": [
            {"h": "1.1 C 语言是什么：从需求到机器指令", "p": [
                "C 语言 1972 年诞生于贝尔实验室，设计目标是「高级语言的表达力 + 汇编级的控制力」。它不自带图形界面或网络库，却凭标准库与体积优势成为操作系统、嵌入式与算法教学的基础语言。",
                "学习 C 的核心价值不是记住多少语法，而是理解内存、地址与函数调用的真实代价。后续 Java、Python、Kotlin 中的数组、栈帧与异常，都能在 C 这里找到底层对应物。",
            ]},
            {"h": "1.2 第一个 C 程序：五行结构拆解", "p": [
                "一个可运行的 C 程序至少包含 main 函数。第一行 #include <stdio.h> 引入标准输入输出头文件，才能使用 printf；int main(void) 是程序入口，return 0 表示正常结束。",
            ], "code": {"cap": "例 1-1　welcome.c：输出社团欢迎卡", "src": """#include <stdio.h>

int main(void) {
    printf("青蓝社团成绩与活动管理平台\\n");
    printf("学期：2026-2027 学年第一学期\\n");
    printf("口号：用 C 语言读懂程序如何运行\\n");
    return 0;
}"""}},
            {"h": "1.3 编译与链接：两条命令看清发生了什么", "p": [
                "IDE 把「保存→编译→链接→运行」包装成一个按钮，但出错时你要知道它停在哪一步。在 MinGW-w64 终端中，gcc -std=c11 welcome.c -o welcome.exe 一条命令即可完成编译与链接。",
                "编译阶段做词法、语法与语义检查，生成 .o 目标文件；链接阶段把 printf 等库函数实现接进来，生成 .exe。出现 undefined reference 多半是链接阶段的问题，而不是语法写错。",
            ], "code": {"cap": "例 1-2　终端编译命令（在源文件所在目录执行）", "src": """gcc -std=c11 -Wall welcome.c -o welcome.exe
welcome.exe"""}},
            {"h": "1.4 开发环境约定与双 AI 分工", "p": [
                "课程统一采用 C11 标准；工程目录与文件名只用英文、数字和下划线，不出现中文与空格，避免部分 Windows 工具链解析路径失败。",
                "Qoder CN 作为编码期副驾驶，负责生成样板与解释报错；DeepSeek 作为答疑老师，负责追问概念、出变式题与复盘。两者给出的代码都要经 GCC 编译验证后才算完成。",
            ]},
        ],
        "map": [
            ("第一组 · 语言定位", ["C 的历史与适用领域", "为什么先学 C 再学 Java/Python", "标准库与平台扩展的区别"]),
            ("第二组 · 程序结构", ["#include 预处理", "main 入口与 return 0", "语句、分号与代码块"]),
            ("第三组 · 构建链路", ["源程序 .c", "编译与目标文件 .o", "链接与可执行文件 .exe", "gcc -Wall 警告开关"]),
            ("第四组 · 工程习惯", ["英文路径约定", "AI 双工具分工", "报错行号定位法"]),
        ],
        "task_cards": [
            {"title": "任务 1-1　制作「我的个人名片」控制台程序", "steps": [
                "新建目录 c_work\\ch01，在其中新建 welcome.c。",
                "输出 3 行：姓名、班级、本学期最想掌握的一项 C 技能。",
                "使用 gcc -std=c11 -Wall welcome.c -o welcome.exe 编译并运行。",
                "故意删掉某行末尾的分号，记录编译器报错原文，再恢复。",
            ], "check": "☐ 源文件路径无中文 ☐ 编译零错误零警告 ☐ 保留一份删分号的报错截图 ☐ 输出含 3 行有效信息"},
            {"title": "任务 1-2　把「一行输出」改成「格式化欢迎卡」", "steps": [
                "在 welcome.c 中增加 printf(\"学号：%s\\n\", \"20260101\");",
                "对比字符串常量与格式占位符 %s 的作用。",
                "用 AI 提问「%s 与 %d 的区别」，把回答改写为一句自己的话记在笔记里。",
            ], "check": "☐ 能解释 %s 的含义 ☐ 输出整齐无多余空行 ☐ 附一条自己改写的 AI 答疑笔记"},
        ],
        "errors": [
            {"msg": "welcome.c:5:5: error: expected ';' before 'return'", "cause": "第 4 行 printf 语句末尾漏了英文分号，编译器在下一行 return 前才发现语句未结束。", "fix": "在报错行号前一行的语句末尾补上英文分号 ; ，注意不要打成中文分号；。"},
            {"msg": "undefined reference to `WinMain' / collect2.exe: error: ld returned 1 exit status", "cause": "main 被拼成 mian 或 Main，链接器找不到程序入口。", "fix": "将入口函数名改为全小写的 int main(void)，保存后重新编译。"},
            {"msg": "error: stray '\\246' in program", "cause": "把中文分号、中文引号或全角括号写进了代码。", "fix": "切换英文输入法，逐字符检查报错位置附近的标点。"},
        ],
        "exercises": [
            "简述编译阶段与链接阶段各自解决什么问题。",
            "把「你好，C 语言」改成两条 printf 输出，观察换行符 \\n 的作用。",
            "为什么课程要求工程路径不能包含中文和空格？举例说明可能遇到的故障。",
        ],
        "ai": [
            "问概念：#include <stdio.h> 中的尖括号和引号有什么区别？",
            "问报错：我的程序报 undefined reference to `WinMain'，先帮我判断是编译还是链接阶段的问题。",
        ],
        "summary": "本章建立了 C 程序的五行骨架，并把「写码—编译—排错」的闭环跑通。后续所有章节都在这条链路上叠加新语法，报错行号与英文标点是最先要养成的检查习惯。",
    },
    {
        "n": 2, "title": "数据类型、运算符与表达式", "hours": 6, "tasks": 5, "module": 2,
        "badge": "8 段式统一体例 ｜ 模块二 · 数据与输入输出",
        "goals": {
            "知识": ["区分整型、浮点型、字符型与 _Bool 的存储语义", "掌握 sizeof 运算符与常见类型的字节数", "掌握算术、关系、逻辑、赋值与自增自减运算符的优先级"],
            "能力": ["为成绩、人数、总分、是否及格选择合适的数据类型", "正确书写隐式转换与强制类型转换", "用表达式计算社团会费与平均分"],
            "素养": ["关注整数溢出与浮点精度边界", "用括号显式表达运算意图，不依赖记忆优先级"],
        },
        "ticket": "社团财务部需要一张「会费核算单」：输入或设定会员人数、单价与折扣，计算应收总额与人均费用，并判断金额是否超过 500 元预警线。要求金额使用 double，人数使用 int，输出保留两位小数。",
        "knowledge": [
            {"h": "2.1 基本数据类型与 sizeof", "p": [
                "C 的基本类型分为整型（int、short、long，配合 signed/unsigned）、浮点型（float、double）与字符型 char。char 本质是 1 字节整数，存储的是字符的 ASCII 编码。",
                "类型的字节数随平台变化，不要凭记忆硬写。用 sizeof(int) 在编译环境里实测最可靠。",
            ], "code": {"cap": "例 2-1　types.c：查看类型大小与字符编码", "src": """#include <stdio.h>

int main(void) {
    printf("char: %zu byte, int: %zu byte\\n", sizeof(char), sizeof(int));
    printf("float: %zu byte, double: %zu byte\\n", sizeof(float), sizeof(double));
    printf("'A' 的 ASCII 码是 %d\\n", 'A');
    return 0;
}"""}},
            {"h": "2.2 常量、变量与命名规范", "p": [
                "变量先声明后使用，命名用小写字母加下划线（如 total_fee），见名知意。不可变的值用 const 修饰或 #define 定义符号常量，避免魔法数字散落各处。",
                "C 语言中赋值是表达式，a = b = 0 合法；但把 == 误写成 if (score = 60) 会把 60 赋给 score 且恒为真，是高频事故。",
            ], "code": {"cap": "例 2-2　fee.c：会费核算中的常量与表达式", "src": """#include <stdio.h>

#define WARN_LINE 500.0

int main(void) {
    const double unit_price = 25.0;
    int members = 18;
    double discount = 0.9;
    double total = members * unit_price * discount;

    printf("人数：%d，应收：%.2f 元\\n", members, total);
    printf("是否超预警线：%s\\n", total > WARN_LINE ? "是" : "否");
    return 0;
}"""}},
            {"h": "2.3 类型转换与自增自减", "p": [
                "整数与浮点混合运算时，int 会自动提升为 double；但 int a = 7 / 2 得到 3（整数除法），要得到 3.5 必须写成 7.0 / 2 或 (double)7 / 2。",
                "i++ 与 ++i 单独成句时效果相同；嵌在复杂表达式中则差别很大，课程约定「自增自减独立成句」，不写依赖求值顺序的表达式。",
            ], "code": {"cap": "例 2-3　cast.c：整数除法与强制转换对照", "src": """#include <stdio.h>

int main(void) {
    int a = 7, b = 2;
    printf("7 / 2 = %d\\n", a / b);
    printf("7.0 / 2 = %.2f\\n", (double)a / b);
    return 0;
}"""}},
        ],
        "map": [
            ("第一组 · 类型", ["int / short / long", "float / double", "char 与 ASCII", "sizeof 实测"]),
            ("第二组 · 变量与常量", ["先声明后使用", "const 与 #define", "小写下划线命名"]),
            ("第三组 · 运算符", ["算术与整数除法", "关系与逻辑 && || !", "赋值与 == 辨析"]),
            ("第四组 · 转换", ["隐式类型提升", "强制类型转换", "自增自减独立成句"]),
        ],
        "task_cards": [
            {"title": "任务 2-1　社团会费核算单", "steps": [
                "新建 fee.c，设定人数 18、单价 25.0、折扣 0.9。",
                "计算应收总额与人均实付，保留两位小数输出。",
                "把人数改为 30，观察是否触发 500 元预警线。",
            ], "check": "☐ 金额使用 double ☐ 输出含两位小数 ☐ 预警判断随人数变化正确"},
            {"title": "任务 2-2　整数除法改错演练", "steps": [
                "写下 int avg = 155 / 4; 并打印结果，记录为什么不是 38.75。",
                "改用 (double)155 / 4 并格式化为 %.2f。",
                "把 if (score == 60) 故意写成 if (score = 60)，观察编译器警告并解释危害。",
            ], "check": "☐ 能解释整数截断 ☐ 编译时打开 -Wall 关注警告 ☐ 能说出 == 与 = 的区别"},
        ],
        "errors": [
            {"msg": "error: initializer type mismatch / warning: assignment makes integer from pointer", "cause": "把字符串字面量赋给 int，或把 double 结果直接存入 int 导致精度丢失。", "fix": "按数据语义声明类型：金额用 double，数量用 int，字符串用 char 数组。"},
            {"msg": "warning: suggest parentheses around assignment used as truth value [-Wparentheses]", "cause": "在 if 条件中把 == 写成了 =，GCC 用警告提示可能写错。", "fix": "改成 if (score == 60)；课程约定常量写在左侧 if (60 == score) 可让漏等号直接编译报错。"},
            {"msg": "error: expected ')' before numeric constant", "cause": "表达式括号不配对，或把 % 误当乘法写。", "fix": "成对检查括号；取余用 %，求幂需自行连乘或使用 math.h 的 pow。"},
        ],
        "exercises": [
            "int x = 5; 求 x += 3; x *= 2; 后 x 的值，并上机验证。",
            "为什么 7 / 2 与 7.0 / 2 结果不同？写出两种得到 3.5 的写法。",
            "为「年龄、体温、性别、是否到场」分别选择 C 类型并说明理由。",
        ],
        "ai": [
            "问概念：int 和 double 混合运算时，类型转换发生在哪一步？",
            "问报错：GCC 提示 -Wparentheses 警告，我的 if 条件哪里可能写错了？",
        ],
        "summary": "本章把「数据怎么存、怎么算」讲清楚。整数除法与 ==/= 混淆是初学者两大坑，凡是涉及金额与比例一律优先用 double，并打开 -Wall 让编译器替你把关。",
    },
    {
        "n": 3, "title": "顺序结构与输入输出", "hours": 6, "tasks": 5, "module": 2,
        "badge": "8 段式统一体例 ｜ 模块二 · 数据与输入输出",
        "goals": {
            "知识": ["掌握 printf 的格式控制：宽度、精度与对齐", "掌握 scanf 的地址传递与返回值含义", "理解顺序结构执行流与输入缓冲区残留问题"],
            "能力": ["编写会员信息录入程序并格式化输出表格", "对非法输入做基本校验", "用 getchar 处理输入缓冲区的换行符"],
            "素养": ["输入输出界面友好，提示明确", "养成检查 scanf 返回值的健壮性习惯"],
        },
        "ticket": "社团招新登记台需要录入 3 位成员的姓名、学号与成绩，并在控制台按对齐表格输出。要求输出列宽整齐、成绩保留一位小数，且当 scanf 读取失败时给出中文提示而不是输出乱码。",
        "knowledge": [
            {"h": "3.1 printf 格式化输出", "p": [
                "printf 的格式串由普通字符与转换说明组成。%d 输出 int，%f 输出 double，%c 输出字符，%s 输出字符串；%.2f 控制小数位，%8.2f 指定总宽度 8 列并右对齐，%-8s 表示左对齐。",
                "输出 Chinese 时在 Windows 控制台可能需要 chcp 65001 或 IDE 使用 UTF-8 编码，乱码属于终端编码设置，不是 C 语法错误。",
            ], "code": {"cap": "例 3-1　format.c：对齐表格输出", "src": """#include <stdio.h>

int main(void) {
    printf("%-10s %-12s %8s\\n", "姓名", "学号", "成绩");
    printf("%-10s %-12s %8.1f\\n", "李小明", "20260101", 88.5);
    printf("%-10s %-12s %8.1f\\n", "张雨桐", "20260102", 92.0);
    return 0;
}"""}},
            {"h": "3.2 scanf：别忘了取地址符 &", "p": [
                "scanf 要把读入的值写回变量，因此普通变量前必须加 &（取地址）；字符数组名本身已是地址，读取字符串时不再加 &。",
                "scanf 返回成功读取的项数。用 if (scanf(\"%d\", &n) != 1) 判断输入是否合法，比直接信任输入更稳妥。",
            ], "code": {"cap": "例 3-2　input.c：带校验的成绩录入", "src": """#include <stdio.h>

int main(void) {
    int score;
    printf("请输入成绩(0-100)：");
    if (scanf("%d", &score) != 1) {
        printf("输入格式错误，需要整数。\\n");
        return 1;
    }
    if (score < 0 || score > 100) {
        printf("成绩超出 0-100 范围。\\n");
        return 1;
    }
    printf("录入成功：%d 分，%s\\n", score, score >= 60 ? "及格" : "不及格");
    return 0;
}"""}},
            {"h": "3.3 输入缓冲区与混合读取", "p": [
                "读完数字后的回车会留在输入缓冲区，紧接着用 %c 读取字符时会读到这个换行符，看起来像「自动跳过」。在 %c 前加一个空格：scanf(\" %c\", &ch)，空格会消耗任意空白字符。",
            ], "code": {"cap": "例 3-3　buffer.c：数字后读取字符", "src": """#include <stdio.h>

int main(void) {
    int no;
    char level;
    printf("输入编号与等级(如 1 A)：");
    scanf("%d %c", &no, &level);
    printf("编号=%d，等级=%c\\n", no, level);
    return 0;
}"""}},
        ],
        "map": [
            ("第一组 · 输出", ["%d / %f / %c / %s", "精度 %.2f 与宽度 %8d", "左对齐 - 与转义 \\n \\t"]),
            ("第二组 · 输入", ["& 取地址", "返回成功项数", "读取字符串不加 &"]),
            ("第三组 · 缓冲区", ["回车残留现象", "scanf(\" %c\") 消空白", "输入校验三问"]),
        ],
        "task_cards": [
            {"title": "任务 3-1　社团成员登记表", "steps": [
                "新建 register.c，用 scanf 读取姓名、学号与成绩。",
                "用 %-10s 与 %8.1f 输出三行对齐表格，表头与分隔线齐全。",
                "输入字母代替成绩，观察程序行为并补上返回值校验。",
            ], "check": "☐ 表格列对齐 ☐ 字符串读取未加 & ☐ 非法输入给出中文提示"},
            {"title": "任务 3-2　成绩等级交互查询", "steps": [
                "读取一个整数成绩，输出「优秀 / 良好 / 及格 / 不及格」。",
                "再读取一个字符 Y/N 决定是否继续，注意缓冲区换行处理。",
            ], "check": "☐ 边界 60/75/90 判定正确 ☐ 字符读取未出现自动跳过 ☐ 有明确操作提示"},
        ],
        "errors": [
            {"msg": "warning: format '%d' expects argument of type 'int *', but argument 2 has type 'int'", "cause": "scanf 中变量前漏写 &，把数值当成了地址。", "fix": "改为 scanf(\"%d\", &score)；读取 char 数组名时才不加 &。"},
            {"msg": "程序输出乱码或读到换行符后直接结束", "cause": "数字后的回车留在缓冲区，被后续 %c 或 gets 读走。", "fix": "在 %c 前加空格 scanf(\" %c\", &ch)，或用 getchar() 吸收换行。"},
            {"msg": "运行时崩溃且提示 segmentation fault", "cause": "scanf(\"%s\", name) 输入超长字符串，写越了字符数组边界。", "fix": "限制宽度 scanf(\"%19s\", name)，数组容量至少比最大字符数多 1 个用于 '\\0'。"},
        ],
        "exercises": [
            "printf(\"%5d|%-5d|\", 12, 34) 的输出是什么？先手算再上机验证。",
            "为什么 scanf(\"%s\", name) 的 name 前没有 &，而 scanf(\"%d\", &age) 需要 &？",
            "给成绩录入程序补上 0～100 范围校验，并写出测试用例。",
        ],
        "ai": [
            "问概念：scanf 的返回值代表什么，为什么建议检查它？",
            "问报错：读完成绩再读 Y/N 时程序直接通过了，如何修复缓冲区问题？",
        ],
        "summary": "顺序结构看似最简单，却是输入健壮性的第一道关口。记住三件事：scanf 普通变量加 &、检查返回值、限制字符串读取宽度。",
    },
    {
        "n": 4, "title": "选择结构程序设计", "hours": 6, "tasks": 6, "module": 3,
        "badge": "8 段式统一体例 ｜ 模块三 · 程序流程控制",
        "goals": {
            "知识": ["掌握 if、else if、else 的互斥分支与嵌套规则", "掌握 switch-case-break-default 的匹配与贯穿机制", "理解短路求值 && 与 || 在边界判断中的作用"],
            "能力": ["实现成绩等级评定、活动报名资格审核", "把多分支条件改写成清晰的 switch 结构", "设计边界测试用例验证分支覆盖"],
            "素养": ["用大括号明确代码块归属，避免悬空 else", "测试 0、60、90、100 等关键边界值"],
        },
        "ticket": "社团活动报名规则：成绩 ≥ 90 可任选题目，75～89 可报提升组，60～74 只能报基础组，低于 60 需先补考。请编写资格审核程序，输入成绩后输出分组与可参加的活动名称，并对 59、60、74、75、89、90 六个边界值逐一测试。",
        "knowledge": [
            {"h": "4.1 if 表达式与分支边界", "p": [
                "C 中非 0 即真、0 即假。多分支条件要按区间从高到低或从低到高顺序排列，避免后面的分支永远不可达。",
                "if 后哪怕只有一条语句也建议加大括号，既防悬空 else，也便于后续加日志。",
            ], "code": {"cap": "例 4-1　grade.c：成绩分组审核", "src": """#include <stdio.h>

int main(void) {
    int score;
    printf("请输入成绩(0-100)：");
    if (scanf("%d", &score) != 1 || score < 0 || score > 100) {
        printf("成绩输入无效。\\n");
        return 1;
    }
    if (score >= 90) {
        printf("自由选题组\\n");
    } else if (score >= 75) {
        printf("能力提升组\\n");
    } else if (score >= 60) {
        printf("基础巩固组\\n");
    } else {
        printf("需先参加补考\\n");
    }
    return 0;
}"""}},
            {"h": "4.2 switch：多分支匹配与贯穿", "p": [
                "switch 适合对同一个整型或字符表达式做等值匹配。每个 case 末尾的 break 不可省略，否则会继续「贯穿」执行下一个分支；default 处理未匹配情况。",
            ], "code": {"cap": "例 4-2　menu.c：菜单选项分发", "src": """#include <stdio.h>

int main(void) {
    int choice;
    printf("1-录入成绩  2-查询排名  3-退出：");
    scanf("%d", &choice);
    switch (choice) {
        case 1:
            printf("进入成绩录入\\n");
            break;
        case 2:
            printf("进入排名查询\\n");
            break;
        case 3:
            printf("再见\\n");
            break;
        default:
            printf("无效选项，请输入 1-3\\n");
            break;
    }
    return 0;
}"""}},
            {"h": "4.3 逻辑运算符与短路求值", "p": [
                "&& 与 || 从左到右短路求值：判断 score >= 0 && score <= 100 时，若左侧为假，右侧不会执行。把可能出错的判断放在左侧，可以挡住除零与越界。",
                "例如分母非零检查写成 den != 0 && a / den > 1，比先做除法再判断安全得多。",
            ]},
        ],
        "map": [
            ("第一组 · if 家族", ["if / else if / else", "大括号与悬空 else", "非 0 即真"]),
            ("第二组 · switch", ["case 常量表达式", "break 防贯穿", "default 兜底"]),
            ("第三组 · 逻辑与边界", ["&& || ! 真值表", "短路求值", "边界用例法"]),
        ],
        "task_cards": [
            {"title": "任务 4-1　活动分组审核器", "steps": [
                "按本章工单规则实现 grade.c，四个分组各输出一行明确提示。",
                "依次输入 59、60、74、75、89、90、-1、101 记录输出。",
                "故意去掉一个 break，观察 switch 贯穿现象并记录。",
            ], "check": "☐ 8 组测试输出全部正确 ☐ 非法成绩给出提示 ☐ 能解释 break 缺失的后果"},
            {"title": "任务 4-2　闰年与活动日期判定", "steps": [
                "输入年份，用 (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0) 判断闰年。",
                "补充测试 1900、2000、2024、2026 四个年份。",
            ], "check": "☐ 1900 为平年、2000 为闰年 ☐ 使用括号明确优先级 ☐ 输出结果含理由"},
        ],
        "errors": [
            {"msg": "error: expected expression before 'case'", "cause": "case 后面漏写常量或把变量当 case 标签；C 语言 case 标签必须是整型常量表达式。", "fix": "使用字面量、const 整型常量或枚举值作为 case 标签，写成 case 1: 形式。"},
            {"msg": "程序执行 case 1 后把 case 2、case 3 的输出一并打印", "cause": "case 分支末尾漏了 break，发生贯穿。", "fix": "每个非空 case 末尾补 break；若刻意共用逻辑，请加注释说明。"},
            {"msg": "输入 60 却判为「需补考」", "cause": "条件顺序写反，先判断了 score > 60 或把 >= 写成 >。", "fix": "按区间高到低排序并明确 >= 与 > 的边界归属，用边界用例回归。"},
        ],
        "exercises": [
            "把 if-else 四分支改写成 switch 可行吗？为什么？什么场景更适合 switch？",
            "写出判断字符 ch 是否为小写字母的条件表达式。",
            "说明 && 与 & 的区别，各举一个适用例子。",
        ],
        "ai": [
            "问概念：switch 的 case 为什么必须是常量表达式？",
            "问报错：为什么我的菜单选 1 会把 2、3 的提示一起输出？",
        ],
        "summary": "选择结构的关键不在语法，而在「边界归属」与「分支互斥」。先用边界表确定 59/60、74/75 等临界值，再写代码，最后用同一组用例回归。",
    },
    {
        "n": 5, "title": "循环结构程序设计", "hours": 8, "tasks": 6, "module": 3,
        "badge": "8 段式统一体例 ｜ 模块三 · 程序流程控制",
        "goals": {
            "知识": ["掌握 for、while、do-while 的适用边界与执行次序", "掌握 break 与 continue 对循环控制流的影响", "理解循环不变量与死循环成因"],
            "能力": ["实现成绩批量录入、求和与平均分统计", "用嵌套循环输出表格与简单图形", "用计数器与标志位控制循环退出"],
            "素养": ["防止边界多算一次或少算一次（差一错误）", "对循环次数设置上限，避免死循环卡死"],
        },
        "ticket": "社团期末要统计 10 位成员的成绩：循环录入并校验 0～100 范围，实时累计总分、最高分与不及格人数，最后输出平均分与及格率。要求输入 -1 可提前结束，且死循环风险可控。",
        "knowledge": [
            {"h": "5.1 for 循环：已知次数优先", "p": [
                "for(初始化; 条件; 更新) 把循环的三要素集中在一行，适合已知循环次数的统计任务。执行顺序是：初始化 → 判断条件 → 循环体 → 更新 → 再判断。",
                "数组下标从 0 到 n-1，循环条件应写 i < n 而不是 i <= n，后者会越界访问一个不存在的元素。",
            ], "code": {"cap": "例 5-1　score_stat.c：定次数成绩统计", "src": """#include <stdio.h>

int main(void) {
    int n = 5, score, sum = 0, max = -1, fail = 0;
    for (int i = 1; i <= n; i++) {
        printf("请输入第 %d 位成员成绩：", i);
        if (scanf("%d", &score) != 1 || score < 0 || score > 100) {
            printf("输入无效，已终止。\\n");
            return 1;
        }
        sum += score;
        if (score > max) { max = score; }
        if (score < 60) { fail++; }
    }
    printf("总分=%d 平均分=%.2f 最高分=%d 不及格=%d 人\\n",
           sum, (double)sum / n, max, fail);
    return 0;
}"""}},
            {"h": "5.2 while 与 do-while：条件驱动与至少一次", "p": [
                "while 先判断后执行，可能一次都不执行；do-while 先执行后判断，至少执行一次，适合「菜单至少显示一次」的交互场景。",
                "循环体内必须有可能改变条件的语句，否则条件恒真就形成死循环。",
            ], "code": {"cap": "例 5-2　menu_loop.c：do-while 菜单", "src": """#include <stdio.h>

int main(void) {
    int choice;
    do {
        printf("1-录入  2-统计  0-退出：");
        scanf("%d", &choice);
        if (choice == 1) {
            printf("录入功能待实现\\n");
        } else if (choice == 2) {
            printf("统计功能待实现\\n");
        } else if (choice != 0) {
            printf("无效选项\\n");
        }
    } while (choice != 0);
    printf("已退出\\n");
    return 0;
}"""}},
            {"h": "5.3 break、continue 与嵌套循环", "p": [
                "break 立即跳出当前一层循环；continue 跳过本次循环剩余语句，直接进入下一次条件判断与更新。",
                "注意：在 for 循环中 continue 仍会执行更新表达式 i++；若把 i++ 误移到 continue 之后，就会死循环。嵌套循环中 break 只影响最内层循环。",
            ], "code": {"cap": "例 5-3　skip.c：continue 与更新位置对照", "src": """#include <stdio.h>

int main(void) {
    for (int i = 1; i <= 6; i++) {
        if (i % 2 == 0) { continue; }   /* 跳过偶数，i++ 仍会执行 */
        printf("%d ", i);
    }
    printf("\\n");
    return 0;
}"""}},
        ],
        "map": [
            ("第一组 · 三种循环", ["for：次数已知", "while：条件驱动", "do-while：至少一次"]),
            ("第二组 · 控制语句", ["break 跳出本层", "continue 跳过本次", "标志位与提前结束"]),
            ("第三组 · 可靠性", ["i < n 防越界", "更新表达式位置", "死循环排查四步"]),
        ],
        "task_cards": [
            {"title": "任务 5-1　成绩批量统计器", "steps": [
                "输入 10 个成绩，累计总分、最高分、最低分与不及格人数。",
                "输入 -1 提前结束，并只统计已录入的有效成绩（防止除以 0）。",
                "分别测试全部及格、全部不及格、提前结束三种情况。",
            ], "check": "☐ 提前结束时平均分按实际人数计算 ☐ 输入 -1 不计入统计 ☐ 无除零崩溃"},
            {"title": "任务 5-2　打印 9×9 乘法表", "steps": [
                "用两层 for 循环输出下三角乘法表，列宽用 %-4d 对齐。",
                "把内层循环条件从 j <= i 改为 j <= 9，观察输出差异。",
            ], "check": "☐ 行列对齐 ☐ 能解释内层循环次数由外层变量决定 ☐ 无差一错误"},
        ],
        "errors": [
            {"msg": "'break' and 'continue' are only allowed inside loops", "cause": "把 break/continue 写在了循环或 switch 之外。", "fix": "检查大括号配对，确认控制语句位于某个 for/while/do-while 块内。"},
            {"msg": "程序无输出且无法结束（死循环）", "cause": "循环条件恒真，或 i++ 被放在 continue 之后导致永远不执行。", "fix": "在循环开头打印 i 观察变化；把更新表达式放回 for 头部或 continue 之前；必要时设最大次数上限。"},
            {"msg": "平均分错误或出现 -858993460 等垃圾值", "cause": "sum 或 count 未初始化，局部变量默认是不确定的栈垃圾值。", "fix": "所有计数器与累加器声明时显式初始化为 0：int sum = 0, count = 0;"},
        ],
        "exercises": [
            "for、while、do-while 各适合什么场景？各举一个社团业务例子。",
            "输出 1～100 中所有能被 3 整除但不能被 5 整除的数，并统计个数。",
            "两段代码唯一差别是 continue 前有无 i++，解释为何一段正常、一段死循环。",
        ],
        "ai": [
            "问概念：for 循环里 continue 之后 i++ 还会执行吗？",
            "问报错：我的统计程序输入 -1 后平均分显示异常，如何按实际人数计算？",
        ],
        "summary": "循环的三要素是初始化、条件与更新。写循环前先想清「一共执行几次、边界算不算、如何退出」，并用哨兵值与最大次数双重保护。",
    },
    {
        "n": 6, "title": "数组与字符串", "hours": 8, "tasks": 7, "module": 4,
        "badge": "8 段式统一体例 ｜ 模块四 · 数组与字符串",
        "goals": {
            "知识": ["掌握一维、二维数组的声明、初始化与下标访问", "理解数组连续存储与越界访问后果", "掌握 C 字符串以 '\\0' 结尾的约定与 string.h 常用函数"],
            "能力": ["用数组批量保存并排序社团成绩", "用字符数组保存姓名并做安全比较与拼接", "编写查找、求极值、去重的数组算法"],
            "素养": ["始终检查下标范围 0～n-1", "为字符串预留 '\\0' 空间，拒绝无界输入"],
        },
        "ticket": "社团要把 10 位成员的成绩放进数组，支持「录入—求平均—找最高分—按升序排序—按姓名查找」五项操作；姓名使用字符数组保存，长度不超过 19 个字符。所有操作必须守住下标与字符串结尾两条安全线。",
        "knowledge": [
            {"h": "6.1 一维数组：连续存储与下标边界", "p": [
                "int scores[10]; 在内存里申请 10 个连续的 int，下标从 0 到 9。数组名scores 是首元素地址，不能用 scores = ... 整体赋值。",
                "C 不检查数组越界。scores[10] 会写到数组之外，轻则数据错乱，重则 segmentation fault。遍历数组统一用 for (int i = 0; i < n; i++)。",
            ], "code": {"cap": "例 6-1　array.c：成绩求极值与冒泡排序", "src": """#include <stdio.h>

#define N 5

int main(void) {
    int a[N] = {78, 92, 65, 88, 71};
    int sum = 0, max = a[0];
    for (int i = 0; i < N; i++) {
        sum += a[i];
        if (a[i] > max) { max = a[i]; }
    }
    printf("平均=%.2f 最高=%d\\n", (double)sum / N, max);

    for (int i = 0; i < N - 1; i++) {
        for (int j = 0; j < N - 1 - i; j++) {
            if (a[j] > a[j + 1]) {
                int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
            }
        }
    }
    for (int i = 0; i < N; i++) { printf("%d ", a[i]); }
    printf("\\n");
    return 0;
}"""}},
            {"h": "6.2 二维数组：表格数据建模", "p": [
                "int matrix[3][4] 表示 3 行 4 列，按行优先连续存放。遍历通常使用双重循环，外层控行、内层控列。",
                "可用于保存「3 位成员 × 4 门课程成绩」，行代表成员、列代表科目。",
            ], "code": {"cap": "例 6-2　matrix.c：成员多科成绩表", "src": """#include <stdio.h>

int main(void) {
    int s[3][3] = { {88, 92, 79}, {76, 85, 90}, {95, 89, 93} };
    for (int i = 0; i < 3; i++) {
        int sum = 0;
        for (int j = 0; j < 3; j++) { sum += s[i][j]; }
        printf("成员 %d 平均分：%.2f\\n", i + 1, (double)sum / 3);
    }
    return 0;
}"""}},
            {"h": "6.3 字符数组与字符串处理", "p": [
                "C 字符串是末尾带 '\\0' 的字符数组。char name[20] 最多存 19 个可见字符；用 scanf(\"%19s\", name) 限制读取宽度，防止写越界。",
                "字符串比较不能用 name == \"李明\"（比较的是地址），要用 strcmp；拼接用 strcat（须确保目标容量足够），求长度用 strlen（不含 '\\0'）。",
            ], "code": {"cap": "例 6-3　str.c：安全输入与字符串比较", "src": """#include <stdio.h>
#include <string.h>

int main(void) {
    char name[20];
    printf("请输入姓名(不超过19字符)：");
    scanf("%19s", name);
    printf("长度=%zu，姓名=%s\\n", strlen(name), name);
    if (strcmp(name, "李明") == 0) {
        printf("找到社团负责人\\n");
    }
    return 0;
}"""}},
        ],
        "map": [
            ("第一组 · 一维数组", ["声明与初始化", "下标 0～n-1", "连续存储与越界", "冒泡排序"]),
            ("第二组 · 二维数组", ["行优先存储", "双重循环遍历", "表格建模"]),
            ("第三组 · 字符串", ["'\\0' 结束标志", "scanf 宽度限制", "strcmp / strlen / strcat"]),
        ],
        "task_cards": [
            {"title": "任务 6-1　成绩排序与查找", "steps": [
                "定义 int scores[10]，循环录入并校验 0～100。",
                "用选择排序或冒泡排序升序排列，输出排序前后对照。",
                "输入一个目标分数，用顺序查找输出首次出现的位置（下标+1）。",
            ], "check": "☐ 下标全部在 0～9 ☐ 排序结果正确 ☐ 未找到时给出明确提示"},
            {"title": "任务 6-2　姓名安全匹配器", "steps": [
                "用 char names[5][20] 保存 5 位成员姓名，逐个用 scanf(\"%19s\", ...) 录入。",
                "输入待查姓名，用 strcmp 遍历匹配并输出结果。",
                "把 scanf 宽度限制去掉后输入超长字符串，记录崩溃或异常现象。",
            ], "check": "☐ 使用 strcmp 而非 == ☐ 输入带宽度限制 ☐ 附一份越界异常记录"},
        ],
        "errors": [
            {"msg": "Exception / segmentation fault (core dumped)", "cause": "访问了数组之外的下标（如 a[10]），或字符串没有 '\\0' 导致 strlen 一直读下去。", "fix": "核对循环条件为 i < n；为字符数组预留结尾空间并用 %19s 限制输入宽度。"},
            {"msg": "error: incompatible types when assigning to type 'int[10]' from type 'int'", "cause": "试图用 scores = 0; 或数组之间直接赋值，数组名不是可修改左值。", "fix": "逐元素赋值或用循环初始化：for (int i=0; i<10; i++) scores[i]=0;"},
            {"msg": "比较姓名时输入相同内容却提示不匹配", "cause": "用 name == \"李明\" 比较了两块内存的地址，而不是字符内容。", "fix": "改用 strcmp(name, \"李明\") == 0；注意头文件 #include <string.h>。"},
        ],
        "exercises": [
            "char s[20] 最多能存多少个可见字符？为什么？",
            "写出把数组 a[10] 中所有低于 60 的元素替换为 60 的循环。",
            "二维数组 int m[4][5] 一共占多少个 int？最后一个元素的下标是什么？",
        ],
        "ai": [
            "问概念：为什么 C 字符串必须以 '\\0' 结尾？",
            "问报错：为什么 strcmp 之前可以直接比较地址，却不能判断姓名是否相同？",
        ],
        "summary": "数组把「批量数据」带进程序，也第一次把「内存边界」交到你手上。下标从 0 开始、字符串留 '\\0'、输入限宽，这三条是防止崩溃的基本纪律。",
    },
    {
        "n": 7, "title": "函数与模块化程序设计", "hours": 8, "tasks": 6, "module": 5,
        "badge": "8 段式统一体例 ｜ 模块五 · 函数与模块化",
        "goals": {
            "知识": ["掌握函数定义、声明（原型）与调用三者的关系", "理解形参与实参、值传递的含义", "掌握局部变量、全局变量与 static 存储类别的作用域"],
            "能力": ["把成绩统计拆分为录入、求平均、排序、输出四个函数", "编写带返回值与无返回值两类函数", "用函数原型解决跨文件与先后调用问题"],
            "素养": ["遵循单一职责，一个函数只做一件事", "函数命名动宾结构，参数不超过 4 个"],
        },
        "ticket": "社团成绩平台进入模块化改造：把原来挤在 main 里的录入、求平均、找最高分、输出报表拆成独立函数，由 main 充当调度员。要求每个函数有清晰的参数表与返回值，并补充函数原型，便于第 12 章综合实战复用。",
        "knowledge": [
            {"h": "7.1 函数定义、原型与调用", "p": [
                "函数定义给出完整实现；函数原型（声明）只写返回类型、函数名与形参类型，以分号结尾。调用在前、定义在后时必须先写原型，否则 GCC 会给出隐式声明警告甚至错误。",
                "main 应当短小清晰，只负责流程调度；业务逻辑放到独立函数，便于单独测试与复用。",
            ], "code": {"cap": "例 7-1　func.c：成绩统计函数拆分", "src": """#include <stdio.h>

double average(const int a[], int n);
int maximum(const int a[], int n);

int main(void) {
    int s[5] = {78, 92, 65, 88, 71};
    printf("平均分=%.2f，最高分=%d\\n", average(s, 5), maximum(s, 5));
    return 0;
}

double average(const int a[], int n) {
    int sum = 0;
    for (int i = 0; i < n; i++) { sum += a[i]; }
    return (double)sum / n;
}

int maximum(const int a[], int n) {
    int max = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] > max) { max = a[i]; }
    }
    return max;
}"""}},
            {"h": "7.2 形参与实参：值传递", "p": [
                "C 的参数传递默认是值传递：调用函数时把实参的值复制一份给形参，函数内修改形参不会影响调用处的实参。数组名作参数时传递的是首地址，因此函数内可以通过下标修改原数组元素。",
                "若希望函数修改某个普通变量，需要传入它的地址（在第 9 章指针中展开）。",
            ], "code": {"cap": "例 7-2　swap.c：值传递对照实验", "src": """#include <stdio.h>

void try_change(int x) {
    x = 999;
}

int main(void) {
    int score = 60;
    try_change(score);
    printf("调用后 score = %d\\n", score);   /* 仍为 60 */
    return 0;
}"""}},
            {"h": "7.3 作用域、生命周期与 static", "p": [
                "局部变量默认 auto，进入代码块创建、离开代码块销毁，未初始化时值不确定。全局变量定义在所有函数之外，默认初始化为 0，整个程序运行期间存在。",
                "static 修饰局部变量可保留上次调用后的值；修饰全局变量与函数则限制其链接范围仅在本文件内，避免多文件同名冲突。",
            ], "code": {"cap": "例 7-3　counter.c：static 局部计数器", "src": """#include <stdio.h>

void visit(void) {
    static int count = 0;   /* 只初始化一次，值跨调用保留 */
    count++;
    printf("累计访问次数：%d\\n", count);
}

int main(void) {
    visit(); visit(); visit();
    return 0;
}"""}},
        ],
        "map": [
            ("第一组 · 函数结构", ["返回类型 / 函数名 / 形参表", "原型声明与定义顺序", "return 与 void"]),
            ("第二组 · 参数传递", ["值传递复制副本", "数组名传递首地址", "const 保护只读数组"]),
            ("第三组 · 作用域", ["局部变量与全局", "static 保留状态", "单一职责与命名"]),
        ],
        "task_cards": [
            {"title": "任务 7-1　成绩模块四件套", "steps": [
                "把第 6 章的成绩程序拆成 input_scores、print_report、get_average、get_max 四个函数。",
                "在 main 之上写齐函数原型，用 const int a[] 保护只读数组参数。",
                "逐个函数测试：空数组之外的最小规模 1 个元素是否正常。",
            ], "check": "☐ main 不超过 20 行 ☐ 原型齐全零警告 ☐ 单元素边界测试通过"},
            {"title": "任务 7-2　值传递与地址传递对比", "steps": [
                "运行 try_change(int x)，记录实参是否改变。",
                "把参数改为数组形式 void bump(int a[], int n)，在函数中把每个元素 +1，观察主函数数组变化。",
                "用一句话写出两种传递的本质区别。",
            ], "check": "☐ 能解释副本与地址的区别 ☐ 实验记录完整 ☐ 代码加注释说明"},
        ],
        "errors": [
            {"msg": "warning: implicit declaration of function 'average' / error: conflicting types for 'average'", "cause": "调用位置在函数定义之前且未写原型，或原型的参数类型与定义不一致。", "fix": "在 main 之前补上完整函数原型，并保证原型与定义的返回类型、参数个数与类型完全一致。"},
            {"msg": "undefined reference to `calc_average'", "cause": "只写了函数原型或调用，忘了写函数体；或多文件编译时漏链接了实现文件。", "fix": "补上函数定义；多文件场景在 gcc 命令中列出全部 .c 源文件。"},
            {"msg": "程序输出 -858993460 等随机值", "cause": "函数内局部变量 sum、count 未初始化就直接累加。", "fix": "声明时赋初值：int sum = 0;；static 变量只初始化一次，仍需显式给初值。"},
        ],
        "exercises": [
            "函数原型与函数定义有什么区别？为什么推荐把原型集中写在 main 之前？",
            "值传递时函数内修改形参，实参会不会变？数组作参数时呢？",
            "写一个函数 int count_pass(const int a[], int n) 统计及格人数，并给出调用示例。",
        ],
        "ai": [
            "问概念：const int a[] 作为形参有什么作用？",
            "问报错：GCC 提示 implicit declaration of function，应该怎么补？",
        ],
        "summary": "函数是控制复杂度的核心工具。把大程序拆成职责单一的小函数，先写原型再写调用，用 const 明确只读参数，程序就从「一整坨」变成可测试、可复用的模块。",
    },
    {
        "n": 8, "title": "预处理命令与工程组织", "hours": 4, "tasks": 3, "module": 5,
        "badge": "8 段式统一体例 ｜ 模块五 · 函数与模块化",
        "goals": {
            "知识": ["理解 #include、#define、条件编译在编译前阶段的作用", "区分对象式宏与带参宏，识别宏展开副作用", "了解多文件工程与头文件防重复包含"],
            "能力": ["用符号常量集中管理课程配置（人数上限、及格线）", "编写安全的带参宏或优先用 static inline 函数", "用 #ifdef 做调试开关"],
            "素养": ["不在宏中写改变实参值的表达式", "把声明放头文件、实现放源文件"],
        },
        "ticket": "社团平台需要一份统一配置：成员上限 50、及格线 60、预警线 500，并能在调试版打印详细日志、发布版关闭日志。请用预处理命令集中管理这些配置，不把数字散落在各个函数里。",
        "knowledge": [
            {"h": "8.1 #include 与头文件职责", "p": [
                "#include 在预处理阶段把目标文件内容原样插入。标准库头文件用尖括号 <stdio.h> 从系统路径查找；自定义头文件用双引号 \"config.h\" 先查当前目录。",
                "头文件放函数原型、结构体定义与宏；源文件放函数实现。头文件首尾使用 #ifndef / #define / #endif 防止重复包含。",
            ], "code": {"cap": "例 8-1　config.h：自定义头文件与防重复包含", "src": """#ifndef CONFIG_H
#define CONFIG_H

#define MAX_MEMBERS 50
#define PASS_LINE   60
#define WARN_FEE    500.0

double calc_fee(int members, double unit_price);

#endif"""}},
            {"h": "8.2 #define 宏与带参宏的陷阱", "p": [
                "宏是文本替换，不做类型检查。带参宏的每个参数与整个表达式都要加括号，例如 #define SQ(x) ((x)*(x))，否则 SQ(1+2) 会被展开成 1+2*1+2 得到 5 而不是 9。",
                "凡涉及副作用（如 i++）或复杂逻辑，优先使用 static inline 函数：它有类型检查、只求值一次，更安全。",
            ], "code": {"cap": "例 8-2　macro.c：括号必要性与 inline 替代", "src": """#include <stdio.h>

#define SQ(x) ((x) * (x))

static inline int square(int x) {
    return x * x;
}

int main(void) {
    int a = 3;
    printf("SQ(1+2)=%d, square(1+2)=%d\\n", SQ(1 + 2), square(1 + 2));
    printf("SQ(a++)=%d, a=%d\\n", SQ(a++), a);
    return 0;
}"""}},
            {"h": "8.3 条件编译与调试开关", "p": [
                "#ifdef DEBUG / #endif 包裹调试输出，编译时加 -DDEBUG 即启用，发布时不加该宏即可关闭，无需删改代码。",
            ], "code": {"cap": "例 8-3　debug.c：调试日志开关", "src": """#include <stdio.h>

int main(void) {
    int score = 88;
#ifdef DEBUG
    printf("[DEBUG] score=%d\\n", score);
#endif
    printf("最终结果：%s\\n", score >= 60 ? "及格" : "不及格");
    return 0;
}"""}},
        ],
        "map": [
            ("第一组 · 包含", ["#include <...> 与 \"...\"", "头文件防重复包含", "声明与实现分离"]),
            ("第二组 · 宏", ["对象式宏", "带参宏全括号", "static inline 替代"]),
            ("第三组 · 条件编译", ["#ifdef / #ifndef", "-DDEBUG 开关", "平台差异适配"]),
        ],
        "task_cards": [
            {"title": "任务 8-1　集中配置文件 config.h", "steps": [
                "新建 config.h，定义 MAX_MEMBERS 50、PASS_LINE 60、WARN_FEE 500.0。",
                "改写第 7 章的成绩统计函数，把硬编码的 60 与 5 替换为符号常量。",
                "把及格线改为 65，只改一处即可验证全站生效。",
            ], "check": "☐ 头文件有防重复包含 ☐ 业务函数无魔法数字 ☐ 改一处配置全局生效"},
            {"title": "任务 8-2　调试开关与宏副作用实验", "steps": [
                "用 #ifdef DEBUG 给成绩程序加详细日志，分别用带与不带 -DDEBUG 编译运行。",
                "对比 #define SQ(x) x*x 与 #define SQ(x) ((x)*(x)) 在 SQ(1+2) 上的结果。",
            ], "check": "☐ 两个版本输出差异清晰 ☐ 能解释宏文本替换 ☐ 给出 inline 替代方案"},
        ],
        "errors": [
            {"msg": "error: macro \"SQ\" requires 1 argument, but only 0 given", "cause": "带参宏调用时参数个数不匹配，或宏名与左括号之间有空格被当成对象式宏。", "fix": "核对宏定义与调用参数个数；带参宏名后紧跟左括号不留空格。"},
            {"msg": "error: unterminated #if / #ifndef", "cause": "条件编译块缺少对应的 #endif。", "fix": "每个 #if/#ifdef/#ifndef 配对一个 #endif，并缩进书写便于核对。"},
            {"msg": "SQ(a++) 后 a 增加了两次，结果不符合预期", "cause": "宏展开导致实参被多次求值，产生副作用。", "fix": "改用 static inline 函数，或对实参先求值存临时变量再传入宏。"},
        ],
        "exercises": [
            "#include <stdio.h> 与 #include \"my.h\" 的查找顺序有何不同？",
            "为什么 #define SQ(x) x*x 在 SQ(1+2) 时出错？写出正确定义。",
            "说明头文件为什么需要 #ifndef 保护，重复包含会导致什么编译错误。",
        ],
        "ai": [
            "问概念：预处理发生在编译的哪一步，宏为什么没有类型检查？",
            "问报错：带参宏传 a++ 后结果异常，应该怎样改写？",
        ],
        "summary": "预处理让配置集中、调试可控、代码可跨文件组织。记住宏是文本替换：全加括号、避免副作用，复杂逻辑用 static inline 函数。",
    },
    {
        "n": 9, "title": "指针与动态内存", "hours": 8, "tasks": 6, "module": 6,
        "badge": "8 段式统一体例 ｜ 模块六 · 指针与复杂类型",
        "goals": {
            "知识": ["理解地址与指针变量、取地址 & 与解引用 *", "掌握指针与数组名的关系及指针算术", "掌握 malloc/free 动态内存管理与常见内存错误"],
            "能力": ["用指针参数为函数实现「修改实参」", "用动态数组按实际人数保存成绩", "排查空指针与野指针导致的崩溃"],
            "素养": ["malloc 后必判空、用完必 free、free 后不再用", "不返回局部变量的地址"],
        },
        "ticket": "社团人数不固定，不能写死 50 个数组槽位。请在程序运行时读取实际人数 n，用 malloc 动态申请 int[n] 保存成绩，完成求平均与排序后释放内存；同时编写一个 swap 函数，通过指针参数真正交换两个成员的成绩。",
        "knowledge": [
            {"h": "9.1 地址、指针变量与解引用", "p": [
                "每个变量在内存中有地址，&x 取出地址，指针变量保存地址，*p 访问该地址上的值。int *p = &score; 读作「p 指向 score」。",
                "未初始化的指针是野指针，解引用它可能立即崩溃；暂时不指向任何对象时应置为 NULL。",
            ], "code": {"cap": "例 9-1　ptr.c：取地址与解引用", "src": """#include <stdio.h>

int main(void) {
    int score = 88;
    int *p = &score;
    printf("score=%d, 地址=%p, *p=%d\\n", score, (void *)&score, *p);
    *p = 95;                 /* 通过指针修改原变量 */
    printf("修改后 score=%d\\n", score);
    return 0;
}"""}},
            {"h": "9.2 指针参数：让函数修改实参", "p": [
                "值传递无法修改普通实参，传入地址即可。函数形参写 int *a、int *b，调用时写 swap(&x, &y)，函数内用 *a 与 *b 交换内容。",
            ], "code": {"cap": "例 9-2　swap_ptr.c：真正交换两个整数", "src": """#include <stdio.h>

void swap(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

int main(void) {
    int x = 60, y = 95;
    swap(&x, &y);
    printf("x=%d, y=%d\\n", x, y);
    return 0;
}"""}},
            {"h": "9.3 指针与数组、动态内存", "p": [
                "数组名在多数表达式中退化为首元素地址，a[i] 等价于 *(a + i)。但数组名是地址常量，不能做 a++；指针变量可以自增。",
                "malloc(n * sizeof(int)) 在堆区申请空间，返回 void* 需强制转换；申请失败返回 NULL，必须判空。使用完毕 free(p)，并把 p 置 NULL 防止悬空指针。",
            ], "code": {"cap": "例 9-3　dynamic.c：按实际人数动态存成绩", "src": """#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n;
    printf("请输入成员人数：");
    if (scanf("%d", &n) != 1 || n <= 0) { return 1; }

    int *scores = (int *)malloc((size_t)n * sizeof(int));
    if (scores == NULL) {
        printf("内存申请失败\\n");
        return 1;
    }
    int sum = 0;
    for (int i = 0; i < n; i++) {
        printf("第 %d 人成绩：", i + 1);
        scanf("%d", &scores[i]);
        sum += scores[i];
    }
    printf("平均分=%.2f\\n", (double)sum / n);
    free(scores);
    scores = NULL;
    return 0;
}"""}},
        ],
        "map": [
            ("第一组 · 指针基础", ["& 取地址 / * 解引用", "NULL 与野指针", "指针类型与步长"]),
            ("第二组 · 指针与函数", ["地址参数修改实参", "数组名退化为指针", "const 指针保护"]),
            ("第三组 · 堆内存", ["malloc / calloc / free", "判空与释放后置 NULL", "内存泄漏与越界"]),
        ],
        "task_cards": [
            {"title": "任务 9-1　指针版成绩交换与排序", "steps": [
                "实现 void swap(int *a, int *b) 并验证调用后实参确实交换。",
                "把冒泡排序改为指针下标写法 *(a + j) > *(a + j + 1)。",
                "故意把 swap(&x, &y) 写成 swap(x, y)，记录编译器警告并解释。",
            ], "check": "☐ 实参交换成功 ☐ 能读懂 *(a+i) 与 a[i] 等价 ☐ 附漏写 & 的警告记录"},
            {"title": "任务 9-2　动态成员成绩表", "steps": [
                "运行时输入人数 n，用 malloc 申请 int[n] 保存成绩。",
                "完成输入、求平均、找最高分，最后 free 并将指针置 NULL。",
                "补充 n <= 0 与 malloc 返回 NULL 的异常分支。",
            ], "check": "☐ malloc 后判空 ☐ 每条成功路径都有 free ☐ free 后指针置 NULL"},
        ],
        "errors": [
            {"msg": "warning: assignment to 'int *' from 'int' makes pointer from integer without a cast", "cause": "把整数值直接赋给指针，常见原因是漏写 & 或把 int 与 int* 混用。", "fix": "传入地址 &x；若确实需要整数地址转换，须显式强转并确认语义正确。"},
            {"msg": "segmentation fault (core dumped)", "cause": "解引用 NULL 或野指针、越界访问动态数组、或 free 后继续访问。", "fix": "malloc 后判空；严格用 0～n-1 下标；free 后立即 p = NULL；不返回局部变量地址。"},
            {"msg": "warning: 'p' is used uninitialized in this function", "cause": "指针未赋初值就解引用。", "fix": "声明时初始化 int *p = NULL;，真正指向有效地址后再使用。"},
        ],
        "exercises": [
            "int a[5] = {1,2,3,4,5}; 中 *(a + 3) 的值是多少？为什么 a++ 不合法？",
            "为什么函数不能 return 局部变量的地址？会引发什么问题？",
            "写出 malloc 申请 n 个 double 并判空的完整代码片段。",
        ],
        "ai": [
            "问概念：数组名和指针变量有哪些相同点与不同点？",
            "问报错：程序偶发 segmentation fault，如何系统排查空指针与野指针？",
        ],
        "summary": "指针让 C 能直接操作地址，也把内存管理责任交给你。&、*、malloc、free 四件事配合起来，才能写出既灵活又稳定的动态数据结构。",
    },
    {
        "n": 10, "title": "结构体、共用体与枚举", "hours": 6, "tasks": 4, "module": 6,
        "badge": "8 段式统一体例 ｜ 模块六 · 指针与复杂类型",
        "goals": {
            "知识": ["掌握 struct 定义、变量初始化与成员访问 . / ->", "掌握 typedef 简化类型名", "了解共用体 union 与枚举 enum 的适用场景"],
            "能力": ["用结构体封装社团成员（姓名、学号、成绩）", "编写结构体数组与结构体指针函数", "用枚举表达活动类型，避免魔法数字"],
            "素养": ["数据建模贴合业务实体", "结构体指针参数优先加 const 防止误改"],
        },
        "ticket": "把散落的姓名数组、学号数组与成绩数组合并为一个 Member 结构体，建立 50 人的成员表，实现「录入—按成绩排序—按学号查找—输出报表」。活动类型用枚举表示（培训、竞赛、志愿服务）。",
        "knowledge": [
            {"h": "10.1 结构体定义与成员访问", "p": [
                "struct 把不同类型的数据打包成一个自定义类型。普通结构体变量用 . 访问成员；结构体指针用 -> 访问成员，p->score 等价于 (*p).score。",
                "typedef struct { ... } Member; 之后可直接用 Member m; 声明变量，省去每次写 struct 关键字。",
            ], "code": {"cap": "例 10-1　member.c：结构体封装社团成员", "src": """#include <stdio.h>

typedef struct {
    char name[20];
    char id[16];
    double score;
} Member;

int main(void) {
    Member m = {"李小明", "20260101", 88.5};
    Member *p = &m;
    printf("姓名=%s 学号=%s 成绩=%.1f\\n", m.name, m.id, m.score);
    p->score = 92.0;
    printf("更新后成绩=%.1f\\n", m.score);
    return 0;
}"""}},
            {"h": "10.2 结构体数组与函数参数", "p": [
                "Member members[50] 保存多名成员。函数接收结构体数组时传首地址，并搭配长度参数 n；只读场景加 const Member *。",
            ], "code": {"cap": "例 10-2　report.c：结构体数组遍历", "src": """#include <stdio.h>

typedef struct {
    char name[20];
    int score;
} Member;

void print_pass(const Member *arr, int n) {
    for (int i = 0; i < n; i++) {
        if (arr[i].score >= 60) {
            printf("%-12s %d\\n", arr[i].name, arr[i].score);
        }
    }
}

int main(void) {
    Member a[3] = {{"李小明", 88}, {"张雨桐", 57}, {"王晨", 92}};
    print_pass(a, 3);
    return 0;
}"""}},
            {"h": "10.3 枚举与共用体", "p": [
                "enum ActivityType { TRAINING, CONTEST, VOLUNTEER }; 让类型取值有名字、可读且可参与比较，默认从 0 开始编号。",
                "union 的所有成员共用同一块内存，大小取最大成员，任一时刻只应保存一个成员的值，常用于节省内存或解析同一数据的不同视图；初学阶段优先使用 struct。",
            ], "code": {"cap": "例 10-3　enum.c：活动类型枚举", "src": """#include <stdio.h>

typedef enum { ACT_TRAINING, ACT_CONTEST, ACT_VOLUNTEER } ActivityType;

int main(void) {
    ActivityType t = ACT_CONTEST;
    switch (t) {
        case ACT_TRAINING:   printf("技能培训\\n"); break;
        case ACT_CONTEST:    printf("学科竞赛\\n"); break;
        case ACT_VOLUNTEER:  printf("志愿服务\\n"); break;
    }
    return 0;
}"""}},
        ],
        "map": [
            ("第一组 · 结构体", ["struct 与 typedef", ". 与 -> 访问", "嵌套与数组"]),
            ("第二组 · 函数协作", ["传结构体指针", "const 保护只读", "按字段排序查找"]),
            ("第三组 · 自定义类型", ["enum 具名常量", "union 共用内存", "选型：何时用 struct"]),
        ],
        "task_cards": [
            {"title": "任务 10-1　Member 结构体成绩表", "steps": [
                "定义含 name、id、score 的 Member 结构体，建立 5 人数组。",
                "编写 print_all 与 find_by_id 两个函数，分别输出全部与按学号查找。",
                "按 score 降序排列并输出前三名。",
            ], "check": "☐ 使用 -> 或 . 正确访问 ☐ 函数参数为 const Member * ☐ 查找未找到有提示"},
            {"title": "任务 10-2　枚举化活动分类", "steps": [
                "为 Member 增加 ActivityType 字段，用 switch 输出活动中文名。",
                "把魔法数字 1/2/3 全部替换为枚举常量。",
                "解释为什么 union 不适合同时保存姓名与成绩。",
            ], "check": "☐ 无魔法数字 ☐ switch 含 default 兜底 ☐ 能说出 union 与 struct 的内存区别"},
        ],
        "errors": [
            {"msg": "error: request for member 'score' in something not a structure or union", "cause": "对普通变量用了 ->，或对指针用了 .；也可能是变量类型声明错误。", "fix": "结构体变量用 m.score，结构体指针用 p->score；检查变量声明是否为 Member 或 Member *。"},
            {"msg": "error: 'struct Member' has no member named 'grade'", "cause": "访问了结构体中未定义的字段名，或拼写不一致。", "fix": "核对 struct 定义里的字段名（如 score），统一命名。"},
            {"msg": "输出姓名时出现乱码或截断", "cause": "字符数组容量不足或输入未限宽，'\\0' 被覆盖。", "fix": "char name[20] 搭配 scanf(\"%19s\", m.name)，或使用 fgets 并去除末尾换行。"},
        ],
        "exercises": [
            "typedef struct 与直接 struct Student 声明变量有什么使用差别？",
            "p->score、(*p).score、arr[i].score 三种写法分别在什么场景使用？",
            "为什么 union 的大小等于最大成员大小，而不是所有成员之和？",
        ],
        "ai": [
            "问概念：结构体指针为什么用 -> 而不用 .？",
            "问报错：GCC 提示 request for member in something not a structure，如何定位？",
        ],
        "summary": "结构体让程序开始「按业务实体建模」。把姓名、学号、成绩封装为 Member，再配合指针与数组，第 12 章的完整成绩管理系统就有了稳固的数据底座。",
    },
    {
        "n": 11, "title": "文件操作与程序调试", "hours": 4, "tasks": 4, "module": 7,
        "badge": "8 段式统一体例 ｜ 模块七 · 文件与程序调试",
        "goals": {
            "知识": ["掌握 FILE 指针与 fopen 打开模式（r/w/a、文本/二进制）", "掌握 fprintf/fscanf 与 fclose 的基本用法", "了解断点调试与单步执行的排错流程"],
            "能力": ["把成员成绩保存到文本文件并从文件重新读入", "对文件打开失败做容错处理", "用断点与监视窗口定位循环与指针错误"],
            "素养": ["打开文件必判空、结束必关闭", "调试先复现、再缩小范围，不盲目改代码"],
        },
        "ticket": "社团成绩不能每次运行都重新录入。请把 Member 成绩表写入 members.txt，程序启动时自动读取，退出时保存更新；若文件不存在则创建空表。同时用断点调试跟踪一次排序过程，记录变量变化。",
        "knowledge": [
            {"h": "11.1 FILE 指针与打开模式", "p": [
                "fopen(\"members.txt\", \"r\") 以只读打开；\"w\" 写模式会清空原文件；\"a\" 追加写；加 b 表示二进制模式（如 \"rb\"、\"wb\"）。",
                "fopen 失败返回 NULL（常见于路径不存在、权限不足或文件被占用），必须判空后再读写。",
            ], "code": {"cap": "例 11-1　file_write.c：写入成绩文件", "src": """#include <stdio.h>

typedef struct {
    char name[20];
    int score;
} Member;

int main(void) {
    Member a[3] = {{"李小明", 88}, {"张雨桐", 92}, {"王晨", 71}};
    FILE *fp = fopen("members.txt", "w");
    if (fp == NULL) {
        printf("文件打开失败\\n");
        return 1;
    }
    for (int i = 0; i < 3; i++) {
        fprintf(fp, "%s %d\\n", a[i].name, a[i].score);
    }
    fclose(fp);
    printf("已保存 3 条记录\\n");
    return 0;
}"""}},
            {"h": "11.2 从文件读取与 EOF 循环", "p": [
                "用 fscanf(fp, \"%19s %d\", name, &score) 逐条读取，返回值为成功匹配的项数；读到文件末尾返回 EOF。循环条件应写成 == 2，避免最后一行被重复处理。",
            ], "code": {"cap": "例 11-2　file_read.c：读取并统计", "src": """#include <stdio.h>

int main(void) {
    FILE *fp = fopen("members.txt", "r");
    if (fp == NULL) {
        printf("未找到数据文件，将使用空表\\n");
        return 0;
    }
    char name[20];
    int score, count = 0, sum = 0;
    while (fscanf(fp, "%19s %d", name, &score) == 2) {
        printf("%-12s %d\\n", name, score);
        sum += score;
        count++;
    }
    if (count > 0) { printf("平均分=%.2f\\n", (double)sum / count); }
    fclose(fp);
    return 0;
}"""}},
            {"h": "11.3 断点调试四步法", "p": [
                "① 在疑似出错的循环或函数入口设断点；② 运行到断点，查看局部变量监视值；③ 单步执行，核对每一步变量是否按预期变化；④ 找到第一个「预期与实际不一致」的位置，再定位根因。",
                "配合 gcc -g -Wall 编译可在 GDB 中查看行号与变量；IDE 的断点调试操作同理。",
            ]},
        ],
        "map": [
            ("第一组 · 文件基础", ["FILE * 与 fopen", "r / w / a / b 模式", "判空与 fclose"]),
            ("第二组 · 读写", ["fprintf / fscanf", "返回值与 EOF 循环", "结构体持久化"]),
            ("第三组 · 调试", ["断点与监视", "单步与变量变化", "-g -Wall 编译"]),
        ],
        "task_cards": [
            {"title": "任务 11-1　成员成绩持久化", "steps": [
                "将第 10 章的 Member 数组写入 members.txt，每人一行「姓名 成绩」。",
                "重新运行程序时先读文件，再追加 1 位新成员，最后整体写回。",
                "删除 members.txt 后再运行，确认程序不崩溃且提示文件不存在。",
            ], "check": "☐ fopen 后判空 ☐ 每次打开都配对 fclose ☐ 缺文件场景有容错"},
            {"title": "任务 11-2　单步调试排序循环", "steps": [
                "在冒泡排序内层 if 处设断点，观察 i、j 与 a[j]、a[j+1] 的变化。",
                "记录一次交换前后数组的状态，验证内层循环上界 N-1-i 的作用。",
            ], "check": "☐ 能说明断点位置选择理由 ☐ 附一组变量变化记录 ☐ 无越界访问"},
        ],
        "errors": [
            {"msg": "segmentation fault 发生在 fopen 之后", "cause": "文件打开失败返回 NULL，未判空就直接 fprintf(fp, ...)。", "fix": "始终在读写前判断 if (fp == NULL) 并提前返回；确认文件路径与工作目录一致。"},
            {"msg": "读取文件时最后一条记录被打印两次", "cause": "用 while (!feof(fp)) 作为循环条件，feof 只在读失败后才置位。", "fix": "改用 while (fscanf(fp, \"%19s %d\", name, &score) == 2) 按实际匹配项数控制循环。"},
            {"msg": "写入中文姓名后记事本打开乱码", "cause": "源文件、控制台与文本文件的编码不一致（UTF-8 与 GBK）。", "fix": "统一编辑器与终端为 UTF-8；跨平台交换文件时在文档中注明编码。"},
        ],
        "exercises": [
            "fopen 的 \"w\" 与 \"a\" 模式有什么区别？误用 \"w\" 会造成什么后果？",
            "为什么不建议用 while (!feof(fp)) 读文件？写出正确循环条件。",
            "简述断点调试四步法，并说明 gcc -g 的作用。",
        ],
        "ai": [
            "问报错：程序一打开文件就崩溃，可能与 NULL 指针有什么关系？",
            "问概念：feof 为什么不能作为循环条件？",
        ],
        "summary": "文件让程序有了「跨运行记忆」，判空与关闭是两条铁律。调试则是一套可复现的方法：设断点、看变量、单步走、锁定第一个异常值。",
    },
    {
        "n": 12, "title": "综合实战：学生成绩管理系统", "hours": 4, "tasks": 4, "module": 8,
        "badge": "8 段式统一体例 ｜ 模块八 · 综合实战与验收",
        "goals": {
            "知识": ["整合结构体、数组、函数、指针、枚举与文件六大知识点", "理解菜单驱动程序的事件循环架构", "掌握分轮迭代验收与回归测试思想"],
            "能力": ["独立完成 6 项功能的控制台成绩管理系统", "用文件读写实现数据持久化", "按 100 分验收表自评并修复缺陷"],
            "素养": ["按迭代交付，每轮都能编译运行", "写清使用说明与已知边界", "用 AI 做代码审查而非代写全部"],
        },
        "ticket": "交付「青蓝社团成绩与活动管理平台」控制台版：启动时从 members.txt 读取成员表，提供 1 录入、2 显示全部、3 按学号查找、4 按成绩排序、5 统计平均分与及格率、6 保存并退出六项功能。每轮迭代都必须可编译、可运行、可演示。",
        "knowledge": [
            {"h": "12.1 系统架构与模块划分", "p": [
                "系统采用「数据 + 函数 + 菜单循环」三层结构：数据层用 Member 数组与 MAX_MEMBERS 上限；业务层拆分为 load、add、show、find、sort、stats、save 七个函数；交互层由 do-while 菜单驱动。",
                "所有函数通过 Member *arr 与 int *count 参数共享状态，避免滥用全局变量。",
            ], "code": {"cap": "例 12-1　main.c：菜单驱动主循环骨架", "src": """#include <stdio.h>
#include "config.h"

int main(void) {
    int choice;
    do {
        printf("\\n===== 青蓝社团成绩与活动管理平台 =====\\n");
        printf("1-录入  2-显示全部  3-查找  4-排序  5-统计  0-保存并退出\\n");
        printf("请选择：");
        if (scanf("%d", &choice) != 1) { break; }
        switch (choice) {
            case 1:  /* add_member(list, &count); */ break;
            case 2:  /* show_all(list, count); */ break;
            case 3:  /* find_by_id(list, count); */ break;
            case 4:  /* sort_by_score(list, count); */ break;
            case 5:  /* print_stats(list, count); */ break;
            case 0:  /* save_all(list, count); */ printf("已保存，再见\\n"); break;
            default: printf("无效选项，请输入 0-5\\n"); break;
        }
    } while (choice != 0);
    return 0;
}"""}},
            {"h": "12.2 四轮迭代路线", "p": [
                "第 1 轮：完成结构体定义与录入/显示全部，能跑通菜单。第 2 轮：加入查找与排序函数，验证下标边界。第 3 轮：加入统计与异常处理（空表、非法成绩、容量满）。第 4 轮：接入文件读写与 100 分验收自评，撰写使用说明。",
            ]},
            {"h": "12.3 回归测试清单", "p": [
                "每次改动后用固定用例回归：空表统计不除零、成绩 0 与 100 边界、重复学号、超过 50 人、文件缺失、非法菜单输入。测试记录写入实训报告。",
            ]},
        ],
        "map": [
            ("第一组 · 数据层", ["Member 结构体", "MAX_MEMBERS 上限", "members.txt 持久化"]),
            ("第二组 · 业务层", ["add / find / sort / stats", "指针参数共享状态", "const 只读保护"]),
            ("第三组 · 交互与验收", ["do-while 菜单", "switch 分发", "四轮迭代与回归测试"]),
        ],
        "task_cards": [
            {"title": "任务 12-1　第 1 轮：骨架与录入显示", "steps": [
                "建立 main.c、config.h、members.c 三个文件，写好函数原型与菜单循环。",
                "实现 add_member 与 show_all，录入 3 位成员并显示表格。",
                "编译零警告，截图记录第 1 轮可运行证据。",
            ], "check": "☐ 菜单可正常进出 ☐ 录入含 0～100 校验 ☐ 编译零错误零警告"},
            {"title": "任务 12-2　第 2 轮：查找与排序", "steps": [
                "实现 find_by_id 与 sort_by_score（降序），未找到时给出提示。",
                "用 5 条含相同成绩的数据回归排序稳定性与下标边界。",
            ], "check": "☐ 查无此人有明确提示 ☐ 排序结果正确 ☐ 无越界访问"},
            {"title": "任务 12-3　第 3 轮：统计与异常防护", "steps": [
                "实现 stats：输出平均分、最高分、最低分、及格率。",
                "对空表、人数已达上限、非法输入三种异常给出中文提示。",
            ], "check": "☐ 空表不除零 ☐ 容量满不越界 ☐ 非法输入不崩溃"},
            {"title": "任务 12-4　第 4 轮：文件持久化与验收", "steps": [
                "启动时 load_all，退出前 save_all，验证重启后数据仍在。",
                "按 100 分自评表逐项打分并附运行截图，用 AI 做一次代码审查。",
            ], "check": "☐ 重启数据不丢失 ☐ 缺文件可正常启动 ☐ 自评表与截图齐全"},
        ],
        "errors": [
            {"msg": "error: too few arguments to function 'add_member'", "cause": "函数原型需要数组指针与计数指针两个参数，调用时只传了一个。", "fix": "按原型补全实参：add_member(list, &count);，其中 count 需传地址才能更新人数。"},
            {"msg": "录入 50 人后继续添加导致数据覆盖", "cause": "未检查 count < MAX_MEMBERS 就写入 list[count]。", "fix": "在 add_member 开头判断 if (count >= MAX_MEMBERS) 并提示容量已满。"},
            {"msg": "空表统计时输出异常浮点值", "cause": "count == 0 时仍计算 sum / count 造成除零。", "fix": "先判断 count > 0 再计算平均分与及格率，否则提示「暂无成员数据」。"},
        ],
        "exercises": [
            "为什么菜单循环选择 do-while 而不是 while？换成 while 需要怎样调整？",
            "若把 count 定义为全局变量而非指针参数，会带来哪些维护风险？",
            "为系统补充一条新功能（如按姓名模糊查找），写出函数原型与调用位置。",
        ],
        "ai": [
            "问代码：帮我审查 add_member 的边界校验是否遗漏了输入失败的情况。",
            "问报错：我的成绩管理系统重启后数据丢失，应该检查 load_all 还是 save_all？",
        ],
        "summary": "综合实战把前 11 章串成一条完整工程链：结构体建模、函数分工、指针传参、文件持久化、菜单调度与回归测试。能从零交付这一系统，即达到本课程的能力目标。",
    },
]

# 任务数由任务卡实际条目自动汇总，避免手工统计与正文不一致
for _c in CHAPTERS:
    _c["tasks"] = len(_c["task_cards"])
for _m in COURSE["modules"]:
    _m["tasks"] = sum(len(_c["task_cards"]) for _c in CHAPTERS if _c["n"] in _m["chapters"])
COURSE["tasks"] = sum(len(_c["task_cards"]) for _c in CHAPTERS)
