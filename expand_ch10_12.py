# -*- coding: utf-8 -*-
"""第 10–12 章扩充教材数据（零基础分层精讲）。"""

EXPAND = {}

EXPAND[10] = {
    "goals_extra": {
        "知识": ["说明 struct 类型定义与变量声明的区别及内存对齐概念", "区分 struct 与 union 的存储方式、enum 的取值规则"],
        "能力": ["用结构体数组与结构体指针对成员数据进行建模与排序", "使用 typedef 简化类型名并写出清晰的函数接口"],
        "素养": ["把同一实体的相关字段打包，避免并行数组失配", "为结构体指针参数加 const 表达只读意图"],
    },
    "map_extra": [
        ("第四组 · 结构体基础", ["struct 类型定义", "成员访问 .", "初始化与赋值", "内存对齐与 sizeof"]),
        ("第五组 · 结构体进阶", ["结构体数组", "结构体指针与 ->", "值传递 vs 指针传递", "typedef 简化"]),
        ("第六组 · 其他构造类型", ["enum 枚举常量", "union 共用体", "嵌套结构体", "动态结构体数组"]),
    ],
    "sections": [
        {
            "h": "10.4 结构体类型定义与成员访问",
            "p": [
                "结构体（struct）把多个不同类型的数据打包成一个自定义类型。定义类型本身不分配内存：struct Member { char name[20]; char id[16]; double score; }; 定义后才可声明变量 struct Member m;，此时编译器按成员顺序为各字段分配内存，sizeof(m) 通常大于各成员字节数之和，因为存在内存对齐（按最大成员边界补齐，以提高 CPU 访问效率）。",
                "访问普通结构体变量的成员用点号 .，如 m.score = 88.5;；声明时可整体初始化：struct Member m = {\"李小明\", \"20260101\", 88.5}; 结构体之间可以直接整体赋值 m2 = m;，这会逐成员复制。",
                "结构体成员也可以是数组或另一个结构体；但结构体类型不能直接包含「自身类型的变量」（会造成无限嵌套），只能包含指向自身类型的指针，这是第 12 章链表等数据结构的基础。",
            ],
            "codes": [
                {
                    "cap": "例 10-4　struct_basic.c：定义、初始化、成员访问与 sizeof",
                    "src": r'''#include <stdio.h>

struct Member {
    char name[20];
    char id[16];
    double score;
};

int main(void) {
    struct Member m = {"李小明", "20260101", 88.5};
    printf("姓名：%s，学号：%s，成绩：%.1f\n", m.name, m.id, m.score);
    printf("sizeof(struct Member) = %zu 字节\n", sizeof(m));

    m.score = 92.0;
    struct Member copy = m;         /* 整体复制 */
    printf("复制后：%s %.1f\n", copy.name, copy.score);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "note",
                "title": "关于内存对齐",
                "items": [
                    "对齐是编译器为加快访问而插入的填充字节，具体布局与平台相关，不要用 sizeof(m) 反推成员偏移。",
                    "需要精确布局（如网络协议、文件格式）时，需专门处理打包/对齐，课程正文不涉及该底层细节。",
                ],
            },
        },
        {
            "h": "10.5 结构体数组、指针与 -> 运算符",
            "p": [
                "结构体数组把多条同类记录连续存放：struct Member team[3]; 访问第 i 条成员用 team[i].score。结合第 6 章的排序算法，按成绩排序时只需交换整条 struct Member 记录，姓名、学号、成绩自动一起移动，彻底解决了「并行数组忘记同步交换」的隐患。",
                "结构体指针保存结构体变量的地址：struct Member *p = &m;。通过指针访问成员可写 (*p).score，但更常用箭头运算符 p->score，两者完全等价。数组名 team 是首元素地址，team[i].score 等价于 (team + i)->score。",
                "结构体作函数参数时，默认仍是值传递：整个结构体被复制一份，结构体较大时开销明显；若不修改原数据，推荐传 const struct Member *p，既避免复制又能防止误改。",
            ],
            "codes": [
                {
                    "cap": "例 10-5　struct_array.c：结构体数组遍历、排序与指针访问",
                    "src": r'''#include <stdio.h>
#include <string.h>

struct Member {
    char name[20];
    char id[16];
    double score;
};

int main(void) {
    struct Member team[3] = {
        {"李小明", "20260101", 88.5},
        {"张雨桐", "20260102", 92.0},
        {"王浩然", "20260103", 76.5}
    };
    /* 按成绩降序冒泡：交换整条记录，字段不会错位 */
    for (int i = 0; i < 2; i++) {
        for (int j = 0; j < 2 - i; j++) {
            if (team[j].score < team[j + 1].score) {
                struct Member t = team[j];
                team[j] = team[j + 1];
                team[j + 1] = t;
            }
        }
    }
    for (struct Member *p = team; p < team + 3; p++) {
        printf("%-10s %-12s %.1f\n", p->name, p->id, p->score);
    }
    return 0;
}''',
                },
            ],
        },
        {
            "h": "10.6 typedef 与 enum：让类型与状态会说话",
            "p": [
                "typedef 为已有类型起别名，不创建新类型、不分配内存。例如 typedef struct Member { ... } Member; 之后可直接写 Member m; 而不必每次重复 struct。数组指针等复杂类型用 typedef 简化后可读性提升明显，如 typedef char Name[20]; 使 Name 表示「20 字节字符数组」。",
                "枚举（enum）定义一组有名字的整数常量：enum Level { LEVEL_FAIL = 0, LEVEL_PASS = 1, LEVEL_EXCELLENT = 2 }; 未显式赋值时从 0 起依次递增（若某项赋值，其后一项自动加 1）。枚举让状态值有名字，比到处写 0、1、2 更不易出错。",
                "枚举变量本质上仍是整数，可与 int 相互赋值，但 C 的检查不如 C++ 严格；课程约定用枚举常量表示状态与分类，配合 switch 使用，并始终提供 default 兜底。",
            ],
            "codes": [
                {
                    "cap": "例 10-6　typedef_enum.c：typedef 简化结构体与枚举状态",
                    "src": r'''#include <stdio.h>

typedef struct {
    char name[20];
    double score;
} Student;

typedef enum { STATE_FAIL = 0, STATE_PASS = 1, STATE_EXCELLENT = 2 } State;

State judge(double score) {
    if (score >= 90) return STATE_EXCELLENT;
    if (score >= 60) return STATE_PASS;
    return STATE_FAIL;
}

int main(void) {
    Student s = {"张雨桐", 92.0};
    switch (judge(s.score)) {
        case STATE_EXCELLENT: printf("%s：优秀\n", s.name); break;
        case STATE_PASS:      printf("%s：及格\n", s.name); break;
        default:              printf("%s：不及格\n", s.name); break;
    }
    return 0;
}''',
                },
            ],
        },
        {
            "h": "10.7 共用体 union：同一块内存的不同解释",
            "p": [
                "共用体（union）与结构体形式相似，但所有成员共用同一块起始内存，sizeof(union) 至少等于最大成员的大小（同样考虑对齐）。任一时刻只有一个成员的值有效，给另一个成员赋值会覆盖原有字节。",
                "共用体适用于「同一对象在不同场景下按不同格式解释」或「节省内存的多选一字段」，例如某条记录的值可能是 int、double 或字符数组，并配一个类型标记 tag 说明当前应按哪种成员解读。",
                "初学者最容易把 union 当 struct 用，同时读写多个成员得到互相覆盖的怪异结果。课程要求：除非有明确的内存复用或协议解析需求，业务数据一律用 struct。",
            ],
            "codes": [
                {
                    "cap": "例 10-7　union_demo.c：union 内存共享与类型标记",
                    "src": r'''#include <stdio.h>

typedef union {
    int i;
    double d;
    char bytes[8];
} Value;

int main(void) {
    Value v;
    printf("sizeof(Value) = %zu\n", sizeof(v));
    v.i = 42;
    printf("写入 int 42 后：i=%d\n", v.i);
    v.d = 3.14;                 /* 覆盖同一块内存，v.i 已失效 */
    printf("写入 double 3.14 后：d=%.2f\n", v.d);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "union 与 struct 的本质区别",
                "items": [
                    "struct：每个成员各占独立内存，可同时有效；sizeof 为各成员之和再加对齐。",
                    "union：所有成员共享起始地址，同时只有一个有效；sizeof 由最大成员决定。",
                    "访问「非当前写入成员」的字节解释结果依赖字节序与表示，不可移植，业务代码中应避免。",
                ],
            },
        },
        {
            "h": "10.8 结构体实战：动态成员表与成绩统计",
            "p": [
                "将结构体数组、指针与动态内存结合，就能把社团成员表升级为「运行时确定容量」的 Member 动态数组：按人数 n 分配 n 个 Member，录入姓名、学号与三项成绩，计算个人平均分与全队统计。",
                "这里体现结构体的最大价值：一个 Member 就是一条完整记录，传参只需传一个指针，排序交换只需交换一个结构体变量，文件保存也可整块写入（参见第 11 章）。后续第 12 章的综合项目正是以这个数据模型为骨架。",
                "编码时仍然坚持「申请 → 判空 → 校验输入 → 释放」流程；任何输入失败分支都要先 free 再退出，避免泄漏。",
            ],
            "codes": [
                {
                    "cap": "例 10-8　member_struct.c：动态结构体成员表（C11）",
                    "src": r'''#include <stdio.h>
#include <stdlib.h>

typedef struct {
    char name[20];
    char id[16];
    double s1, s2, s3;
    double avg;
} Member;

int main(void) {
    int n;
    printf("成员人数：");
    if (scanf("%d", &n) != 1 || n <= 0) return 1;

    Member *list = (Member *)malloc((size_t)n * sizeof(*list));
    if (list == NULL) return 1;

    for (int i = 0; i < n; i++) {
        printf("第 %d 位：姓名 学号 成绩1 成绩2 成绩3：", i + 1);
        if (scanf("%19s %15s %lf %lf %lf",
                  list[i].name, list[i].id,
                  &list[i].s1, &list[i].s2, &list[i].s3) != 5) {
            free(list);
            printf("输入格式错误。\n");
            return 1;
        }
        list[i].avg = (list[i].s1 + list[i].s2 + list[i].s3) / 3.0;
    }
    printf("\n%-10s %-14s %6s %6s %6s %8s\n",
           "姓名", "学号", "成绩1", "成绩2", "成绩3", "平均分");
    for (int i = 0; i < n; i++) {
        Member *p = &list[i];
        printf("%-10s %-14s %6.1f %6.1f %6.1f %8.2f\n",
               p->name, p->id, p->s1, p->s2, p->s3, p->avg);
    }
    free(list);
    list = NULL;
    return 0;
}''',
                },
            ],
            "faq": [
                ("为什么定义 struct Member { ... }; 后还要写 struct Member m;？", "struct Member 定义的是「类型模板」，不分配内存；声明变量才分配内存。用 typedef 起别名后就可简写为 Member m;。"),
                ("-> 和 . 什么时候用哪个？", "结构体变量用 .（m.score），指向结构体的指针用 ->（p->score）。等价关系：p->score 就是 (*p).score。"),
            ],
        },
    ],
    "errors_extra": [
        {
            "msg": "error: 'Member' does not name a type / unknown type name 'Member'",
            "cause": "只写了 struct Member { ... }; 却直接写 Member m;，没有使用 struct 关键字或 typedef。",
            "fix": "写 struct Member m;，或定义时加 typedef：typedef struct { ... } Member;。",
        },
        {
            "msg": "error: request for member 'score' in something not a structure or union",
            "cause": "对结构体指针使用了点号，如 p.score，或对普通结构体变量用了 ->。",
            "fix": "指针用 ->（p->score）或先解引用（(*p).score）；变量用 .（m.score）。",
        },
        {
            "msg": "error: flexible array member / invalid use of struct with self reference",
            "cause": "在 struct 内部定义了自身类型的变量成员，例如 struct Node { struct Node next; };。",
            "fix": "改为自引用指针 struct Node { struct Node *next; };，指针大小确定，不会无限嵌套。",
        },
        {
            "msg": "结构体排序后姓名与成绩错位（并行数组遗留问题）",
            "cause": "仍用两个并行数组存储记录，只交换了成绩数组。",
            "fix": "改用结构体数组，交换时整条记录一起交换：Member t = a[j]; a[j] = a[j+1]; a[j+1] = t;。",
        },
    ],
    "exercises": {
        "concept": [
            "struct 与 union 在内存分配上有何本质区别？各适合什么场景？",
            "typedef struct { ... } Member; 与 struct Member { ... }; 两种写法在声明变量时有什么不同？",
            "为什么结构体指针访问成员用 ->，而结构体变量用 .？",
            "enum Color { RED, GREEN = 3, BLUE }; 中 RED、GREEN、BLUE 的值分别是多少？",
        ],
        "read": [
            "阅读 struct P { int x, y; }; struct P a = {1,2}, *p = &a; 求 a.x、(*p).y、p->x + p->y。",
            "若 sizeof(char[20]) + sizeof(char[16]) + sizeof(double) = 44，为什么例 10-4 中 sizeof(struct Member) 可能是 48？",
            "union U { int i; char c[4]; }; 执行 u.i = 0x41424344; 后 u.c 的内容能直接当作字符串输出吗？为什么？",
        ],
        "code": [
            {
                "q": "定义 Book 结构体（书名 char[30]、作者 char[20]、价格 double），录入 2 本书并输出价格较高那本的完整信息。",
                "hint": "用结构体数组 Book books[2];，比较 books[0].price 与 books[1].price。",
                "ref": {
                    "cap": "参考代码　book_struct.c（C11）",
                    "src": r'''#include <stdio.h>

typedef struct {
    char title[30];
    char author[20];
    double price;
} Book;

int main(void) {
    Book b[2];
    for (int i = 0; i < 2; i++) {
        printf("第 %d 本：书名 作者 价格：", i + 1);
        if (scanf("%29s %19s %lf", b[i].title, b[i].author, &b[i].price) != 3) return 1;
    }
    Book *p = (b[0].price >= b[1].price) ? &b[0] : &b[1];
    printf("较贵：《%s》，作者 %s，%.2f 元\n", p->title, p->author, p->price);
    return 0;
}''',
                },
            },
        ],
    },
    "ai_extra": [
        "问建模：为「社团活动」设计结构体字段（名称、日期、人数、负责人、类型），并说明各字段类型选择理由。",
        "问辨析：什么时候应该用 struct，什么时候应该用 union？举一个 union 合理的例子。",
        "问审查：帮我检查这段结构体数组排序代码，是否会出现字段错位或下标越界。",
        "问迁移：如果我要把结构体数组改成动态扩容，需要维护哪两个变量？",
    ],
    "summary_points": [
        "struct 打包同一实体的多个字段，避免并行数组失配；变量用 .、指针用 ->。",
        "结构体参数优先传 const 指针，既避免整体复制又表达只读意图。",
        "typedef 简化类型名，enum 用有名字的整数常量表达状态，union 共享内存而非并存。",
        "结构体数组与 malloc 结合，就可以构建运行时容量可变的成员数据模型。",
    ],
    "next": "第 11 章让数据「留下来」：文件读写与 GDB 系统化调试。",
}

EXPAND[11] = {
    "goals_extra": {
        "知识": ["说明 FILE * 文件指针与文本/二进制打开模式的区别", "解释 feof() 的正确使用时机与 fclose 的必要性"],
        "能力": ["用 fprintf/fscanf 与 fgets 完成成绩表的保存与读取", "使用 gcc -g 与 GDB 的 break/run/next/print 定位运行期错误"],
        "素养": ["每次 fopen 后检查返回值，每次操作结束都 fclose", "遇到崩溃先复现、再设断点观察变量，而非随意改代码碰运气"],
    },
    "map_extra": [
        ("第四组 · 文件基础", ["FILE * 流指针", "fopen / fclose", "文本模式 vs 二进制模式", "路径与权限"]),
        ("第五组 · 读写方式", ["fprintf / fscanf", "fgets / fputs", "fread / fwrite", "feof / ferror"]),
        ("第六组 · 定位与调试", ["fseek / ftell / rewind", "gcc -g 调试信息", "GDB 断点与单步", "四步排错法"]),
    ],
    "sections": [
        {
            "h": "11.4 文件与流：FILE * 与打开模式",
            "p": [
                "C 把文件抽象为「字节流」，用 FILE *（定义在 stdio.h）表示打开的文件句柄。操作文件遵循固定三步：fopen 打开获得指针 → 读写操作 → fclose 关闭。关闭非常重要：输出数据可能还留在缓冲区里，fclose 会把它刷入磁盘并释放系统资源；不关闭可能造成数据丢失或文件被占用。",
                "fopen 的第一个参数是路径，第二个是模式字符串。文本模式下 Windows 会把 \\n 与 \\r\\n 相互转换，二进制模式原样读写字节。模式后加 + 表示可读可写；r 要求文件已存在，w 会清空原文件（不存在则新建），a 在末尾追加。",
                "fopen 失败时返回 NULL（路径不存在、无权限、磁盘满等），必须检查并给出中文提示，切忌直接对 NULL 读写导致程序崩溃。",
            ],
            "table": {
                "cap": "表 11-1　fopen 打开模式速查",
                "head": ["模式", "含义", "文件不存在时", "原有内容"],
                "rows": [
                    ["\"r\"", "文本只读", "失败返回 NULL", "保留"],
                    ["\"w\"", "文本只写", "自动新建", "清空"],
                    ["\"a\"", "文本追加写", "自动新建", "保留，写到末尾"],
                    ["\"r+\"", "文本读写", "失败返回 NULL", "保留"],
                    ["\"w+\"", "文本读写", "自动新建", "清空"],
                    ["\"rb\" / \"wb\"", "二进制读 / 写", "r 失败；w 新建", "w 清空"],
                ],
            },
            "codes": [
                {
                    "cap": "例 11-4　file_open.c：安全打开与关闭文件",
                    "src": r'''#include <stdio.h>

int main(void) {
    FILE *fp = fopen("scores.txt", "w");
    if (fp == NULL) {
        printf("无法创建 scores.txt，请检查当前目录写权限。\n");
        return 1;
    }
    fprintf(fp, "姓名,成绩\n");
    fprintf(fp, "李小明,88.5\n");
    if (fclose(fp) != 0) {
        printf("关闭文件时出错。\n");
        return 1;
    }
    printf("已写入 scores.txt\n");
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "w 模式会直接清空原文件",
                "items": [
                    "对已有重要数据文件使用 \"w\" 会立刻截断为 0 字节，且不可撤销；只想追加请用 \"a\"。",
                    "写关键文件时，可先写临时文件再替换，避免中途失败损坏原数据。",
                ],
            },
        },
        {
            "h": "11.5 顺序读写三组函数：按格式、按行、按块",
            "p": [
                "第一组 fprintf / fscanf 与 printf / scanf 用法几乎一致，只是第一个参数改为 FILE *。适合读写结构规整的文本记录，如「姓名 学号 成绩」。注意 fscanf 读取字符串同样要限宽，例如 %19s。",
                "第二组 fgets / fputs 按行读写文本。fgets(buf, sizeof(buf), fp) 最多读 sizeof(buf)-1 个字符，遇到换行或 EOF 停止，并自动补 '\\0'；它会把 '\\n' 一起保留，可用 strcspn 去掉。读整行文本（含空格）优先用 fgets，比 fscanf 安全。",
                "第三组 fread / fwrite 按字节块读写二进制，常用于结构体数组整体存取：fwrite(list, sizeof(Member), n, fp)。优点是速度快、保真度高；缺点是文件不可直接用记事本查看，且结构体含指针时直接写盘没有意义（写出的是地址而非数据）。",
            ],
            "codes": [
                {
                    "cap": "例 11-5　file_rw.c：文本逐行复制（fgets + fputs）",
                    "src": r'''#include <stdio.h>
#include <string.h>

int main(void) {
    char line[128];
    FILE *src = fopen("scores.txt", "r");
    if (src == NULL) {
        printf("源文件或路径 scores.txt 不存在。\n");
        return 1;
    }
    FILE *dst = fopen("scores_backup.txt", "w");
    if (dst == NULL) {
        fclose(src);
        printf("无法创建备份文件。\n");
        return 1;
    }
    while (fgets(line, sizeof(line), src) != NULL) {
        fputs(line, dst);
    }
    fclose(dst);
    fclose(src);
    printf("备份完成。\n");
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "key",
                "title": "三组函数的选用原则",
                "items": [
                    "自己程序生成、自己程序读取的规整表格：fprintf / fscanf 最方便。",
                    "日志、配置、含空格的整行文本：fgets / fputs 最安全。",
                    "大量同类型结构体记录且不要求人类可读：fread / fwrite 最高效。",
                ],
            },
        },
        {
            "h": "11.6 文件定位、错误检查与 feof 的正确用法",
            "p": [
                "fseek(fp, offset, origin) 移动文件位置指针，origin 可取 SEEK_SET（文件头）、SEEK_CUR（当前位置）、SEEK_END（文件尾）；ftell(fp) 返回当前偏移（字节数，long 类型），rewind(fp) 回到开头。文本模式下 fseek 的可移植性有限，最可靠的是以 SEEK_SET 配合 ftell 得到的偏移。",
                "初学者常写 while (!feof(fp)) { fscanf(...); }，这是错误模式：feof 只有在「一次读取已经失败并到达文件尾」之后才变为真，因此循环体会多执行一次，用上轮遗留数据产生重复记录。正确写法是直接用读取函数的返回值作循环条件：while (fscanf(fp, ...) == 期望项数) 或 while (fgets(...) != NULL)。",
                "ferror(fp) 用于区分「正常到达文件尾」与「读写出错」；fflush(fp) 强制把输出缓冲区写入文件（输入流不要用 fflush）。",
            ],
            "codes": [
                {
                    "cap": "例 11-6　file_check.c：正确的读取循环与文件大小",
                    "src": r'''#include <stdio.h>

int main(void) {
    FILE *fp = fopen("scores.txt", "r");
    if (fp == NULL) return 1;
    fseek(fp, 0, SEEK_END);
    long size = ftell(fp);
    rewind(fp);

    char line[128];
    int lines = 0;
    while (fgets(line, sizeof(line), fp) != NULL) {
        lines++;
        printf("%d: %s", lines, line);
    }
    if (ferror(fp)) {
        printf("读取过程中发生错误。\n");
    }
    printf("文件大小约 %ld 字节，共 %d 行\n", size, lines);
    fclose(fp);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "不要用 while (!feof(fp)) 作循环条件",
                "items": [
                    "feof 是「事后」标志，只有读到末尾之后才置 1，所以循环会多跑一次。",
                    "正确：while (fgets(buf, sizeof(buf), fp) != NULL) 或 while (fscanf(fp, \"%19s %lf\", name, &s) == 2)。",
                ],
            },
        },
        {
            "h": "11.7 GDB 调试四步法：从崩溃到根因",
            "p": [
                "编译期错误有行号提示，运行期错误（崩溃、结果不对、死循环）就要靠调试器。第一步：用 gcc -std=c11 -g -Wall 编译，-g 把源码行号信息写进可执行文件；第二步：gdb app.exe 启动，用 break main 或 break 行号设断点，run 运行到断点暂停；",
                "第三步：用 next（n，单步不进函数）、step（s，单步进入函数）、print 变量名（p，查看当前值）、continue（c，继续到下一个断点）观察程序状态；第四步：崩溃后用 backtrace（bt）查看调用栈，定位崩溃发生在哪一层函数。",
                "除了 GDB，最朴素也最有效的手段是「在怀疑位置加 printf 打印关键变量」：先确认输入值是否正确，再看中间计算结果在哪一步偏离预期，逐步缩小范围。调完记得删掉临时打印或用 #ifdef DEBUG 包起来。",
            ],
            "codes": [
                {
                    "cap": "例 11-7　GDB 常用会话示例（先 gcc -std=c11 -g -Wall main.c -o app.exe）",
                    "src": r'''gdb app.exe
(gdb) break main              # 在 main 入口设断点
(gdb) run                     # 运行到断点
(gdb) next                    # 执行下一行（不进入函数）
(gdb) print score             # 查看变量 score 当前值
(gdb) break 25                # 在第 25 行再设一个断点
(gdb) continue                # 继续运行
(gdb) backtrace               # 崩溃时查看调用栈
(gdb) quit                    # 退出调试器''',
                },
            ],
            "table": {
                "cap": "表 11-2　常见症状与首选排查动作",
                "head": ["症状", "可能原因", "排查动作"],
                "rows": [
                    ["运行时 Segmentation fault", "野指针 / 空指针 / 数组越界", "gdb 下 backtrace 看崩溃行，print 指针值"],
                    ["死循环", "循环变量未更新或条件写反", "在循环内设断点，连续 next 观察变量变化"],
                    ["结果差一点", "边界条件或整数除法截断", "打印输入与中间值，检查 < 与 <=、/ 与 %.2f"],
                    ["文件读不到", "路径错误或文件未创建", "检查 fopen 返回值、当前工作目录"],
                ],
            },
        },
        {
            "h": "11.8 文件实战：成绩表持久化保存与读取",
            "p": [
                "把文件读写与第 10 章结构体结合，就能让社团成绩表真正「留下来」：每行保存一条记录，字段间用空格或逗号分隔，例如「李小明 20260101 88.5」。保存用 fprintf 逐条写入；读取时用 fscanf 按相同格式逐条读回，直到返回值不足项数为止。",
                "读写格式必须严格一致，否则读取会错位；建议在新版本程序里为文件加第一行表头或版本号，便于兼容与校验。文本文件可用记事本直接检查，非常适合初学阶段核对数据。",
                "这段代码是第 12 章综合项目「保存 / 加载」菜单功能的直接基础，把读写各封装成函数后，主程序只需在对应菜单项调用即可。",
            ],
            "codes": [
                {
                    "cap": "例 11-8　persist.c：结构体成绩表保存与读回（C11）",
                    "src": r'''#include <stdio.h>

#define MAX_N 50
#define FILE_NAME "members.txt"

typedef struct {
    char name[20];
    char id[16];
    double score;
} Member;

int save_all(const Member a[], int n) {
    FILE *fp = fopen(FILE_NAME, "w");
    if (fp == NULL) return 0;
    for (int i = 0; i < n; i++) {
        fprintf(fp, "%19s %15s %.1f\n", a[i].name, a[i].id, a[i].score);
    }
    return fclose(fp) == 0 ? 1 : 0;
}
int load_all(Member a[], int max_n) {
    FILE *fp = fopen(FILE_NAME, "r");
    if (fp == NULL) return 0;
    int n = 0;
    while (n < max_n &&
           fscanf(fp, "%19s %15s %lf", a[n].name, a[n].id, &a[n].score) == 3) {
        n++;
    }
    fclose(fp);
    return n;
}

int main(void) {
    Member list[MAX_N] = {
        {"李小明", "20260101", 88.5},
        {"张雨桐", "20260102", 92.0}
    };
    if (!save_all(list, 2)) {
        printf("保存失败。\n");
        return 1;
    }
    Member loaded[MAX_N];
    int n = load_all(loaded, MAX_N);
    printf("从 %s 读回 %d 条记录：\n", FILE_NAME, n);
    for (int i = 0; i < n; i++) {
        printf("%-10s %-12s %.1f\n", loaded[i].name, loaded[i].id, loaded[i].score);
    }
    return 0;
}''',
                },
            ],
        },
    ],
    "errors_extra": [
        {
            "msg": "fopen 返回 NULL，程序一运行就崩溃",
            "cause": "文件路径不存在、相对路径基于的工作目录与预期不同，或文件被占用；未检查返回值直接读写。",
            "fix": "始终 if (fp == NULL) { perror(\"fopen\"); return 1; }；在终端确认当前目录与文件位置。",
        },
        {
            "msg": "读取文件时最后一行被重复输出一遍",
            "cause": "使用 while (!feof(fp)) 循环，feof 在最后一次读失败后才置真，导致多处理一次旧数据。",
            "fix": "改用 while (fgets(...) != NULL) 或 while (fscanf(...) == 期望项数)。",
        },
        {
            "msg": "写入后立即打开 txt 文件是空的或内容不全",
            "cause": "未调用 fclose（或程序异常退出），输出仍滞留在缓冲区中。",
            "fix": "每次写完都 fclose(fp)；需要立即落盘但不关闭时调用 fflush(fp)。",
        },
        {
            "msg": "GDB 提示「No symbol table info available」",
            "cause": "编译时没有加 -g，可执行文件不含源码行号与符号信息。",
            "fix": "重新执行 gcc -std=c11 -g -Wall main.c -o app.exe 后再调试。",
        },
    ],
    "exercises": {
        "concept": [
            "fopen 的 \"r\"、\"w\"、\"a\" 三种模式在「文件不存在」与「文件已存在」时行为有何不同？",
            "为什么不能写 while (!feof(fp)) 读取文件？给出正确的循环写法。",
            "文本模式与二进制模式有何区别？什么时候必须用 \"rb\"/\"wb\"？",
            "为什么编译调试版要加 -g？next 与 step 有什么不同？",
        ],
        "read": [
            "阅读例 11-8，若 members.txt 中只有 1 条完整记录与 1 条残缺行，load_all 会返回多少？为什么？",
            "fseek(fp, 0, SEEK_END); long n = ftell(fp); 的作用是什么？",
            "下面代码有什么问题：FILE *fp = fopen(\"data.txt\", \"r\"); fscanf(fp, \"%d\", &x); fclose(fp);",
        ],
        "code": [
            {
                "q": "编写程序 append_score.c：向 scores.txt 追加一条「姓名 成绩」记录（使用 \"a\" 模式），随后以 \"r\" 模式读出并打印全部内容。",
                "hint": "追加用 fprintf(fp, \"%19s %.1f\\n\", name, score); 读取用 fgets 循环。",
                "ref": {
                    "cap": "参考代码　append_score.c（C11）",
                    "src": r'''#include <stdio.h>

int main(void) {
    char name[20];
    double score;
    char line[128];

    printf("姓名与成绩：");
    if (scanf("%19s %lf", name, &score) != 2) return 1;

    FILE *fp = fopen("scores.txt", "a");
    if (fp == NULL) {
        printf("打开文件失败。\n");
        return 1;
    }
    fprintf(fp, "%s %.1f\n", name, score);
    fclose(fp);

    fp = fopen("scores.txt", "r");
    if (fp == NULL) return 1;
    printf("=== 当前文件内容 ===\n");
    while (fgets(line, sizeof(line), fp) != NULL) {
        printf("%s", line);
    }
    fclose(fp);
    return 0;
}''',
                },
            },
        ],
    },
    "ai_extra": [
        "问调试：我的程序出现 Segmentation fault，以下是 gdb backtrace 输出，帮我判断最可能哪一行出错。",
        "问文件：为什么我的程序读文件最后多出一行旧数据？帮我检查 feof 的用法。",
        "问设计：为社团成员表设计文本文件格式，要求含表头与姓名（可能含空格），给出读写方案。",
        "问排查：fopen 返回 NULL 时应该收集哪些信息来定位路径或权限问题？",
    ],
    "summary_points": [
        "文件操作三步：fopen（必查 NULL）→ 读写 → fclose（必关闭）；w 清空、a 追加、r 要求已存在。",
        "按格式用 fprintf/fscanf，按行用 fgets/fputs，按块用 fread/fwrite；读取循环依靠函数返回值，不用 while(!feof)。",
        "fseek/ftell/rewind 定位，ferror 判错，fflush 立即刷出缓冲区。",
        "调试四步：gcc -g 编译 → break/run 设断点 → next/step/print 观察 → backtrace 定位崩溃栈。",
    ],
    "next": "第 12 章把前 11 章全部能力汇聚成一个可运行、可持续迭代的学生成绩管理系统。",
}

EXPAND[12] = {
    "goals_extra": {
        "知识": ["说明菜单状态机、动态数组容量管理与模块间调用关系", "说出「添加/查询/修改/删除/排序/统计/持久化」各模块的输入输出约定"],
        "能力": ["独立完成一个 150 行以上、可编译零警告的综合控制台程序", "按 100 分验收清单逐项自测并修复运行期缺陷"],
        "素养": ["按功能迭代交付，每完成一个模块就编译测试一次", "对用户输入、文件失败与内存释放给出完整防护"],
    },
    "map_extra": [
        ("第四组 · 架构设计", ["Member 数据模型", "动态数组 capacity/count", "菜单状态机", "模块职责划分"]),
        ("第五组 · 核心功能", ["添加与显示", "按学号查询/修改/删除", "成绩排序", "平均分与及格率"]),
        ("第六组 · 交付验收", ["文本文件保存/加载", "输入与内存防护", "gcc -Wall 零警告", "100 分自评清单"]),
    ],
    "sections": [
        {
            "h": "12.4 需求拆解与数据模型：先画骨架再写代码",
            "p": [
                "综合项目不是把前面语法堆在一起，而是按「数据模型 + 功能清单 + 交互流程」三步设计。数据模型用第 10 章的结构体描述一名成员：姓名、学号、成绩三个字段；存储用第 9 章的动态数组，维护「当前已用数量 count」与「已分配容量 capacity」两个整数。",
                "功能清单覆盖 8 个菜单项：1 添加成员、2 显示全部、3 按学号查询、4 修改成绩、5 删除成员、6 成绩排序、7 统计概览、8 保存/加载与退出。每个功能对应一个独立函数，main 只负责显示菜单与分发调用，保持第 7 章「高内聚、低耦合」的模块化原则。",
                "交互流程是一个典型的菜单状态机：显示菜单 → 读取整数选择 → switch 分发 → 执行完回到菜单，直到选择「退出」才 break 并释放全部内存。全部功能选项用整数，可避开 %c 读取换行符的麻烦。",
            ],
            "table": {
                "cap": "表 12-1　项目模块与对应知识点",
                "head": ["模块", "核心函数", "依赖章节"],
                "rows": [
                    ["数据模型", "struct Member / ensure_capacity", "第 9、10 章"],
                    ["添加与显示", "add_member / show_all", "第 3、6、9 章"],
                    ["查询修改删除", "find_by_id / modify / delete", "第 4、5、10 章"],
                    ["排序与统计", "sort_desc / show_stats", "第 5、6、7 章"],
                    ["保存与加载", "save_file / load_file", "第 11 章"],
                    ["菜单与退出", "main / free_all", "第 4、7、9 章"],
                ],
            },
        },
        {
            "h": "12.5 添加与显示模块：动态扩容与整齐表格",
            "p": [
                "添加成员前先调用 ensure_capacity() 检查容量：若 count == capacity，就把 capacity 翻倍（初始为 4），用 realloc 申请新空间，并先用临时指针接收以防失败丢失原地址。录入时校验姓名非空、成绩在 0～100 之间、学号不重复。",
                "显示模块先判断 count == 0 并给出「暂无数据」提示，避免空表；随后用 printf 的 %-10s、%-14s、%8.1f 输出表头与每条记录，使列宽整齐。",
                "这两个模块做完就应立即编译运行：能添加 3 条并整齐显示，说明动态数组、结构体与格式化输出三块已经打通。",
            ],
            "codes": [
                {
                    "cap": "例 12-4　ensure.c：动态容量管理（可复用函数）",
                    "src": r'''#include <stdio.h>
#include <stdlib.h>

typedef struct { char name[20]; char id[16]; double score; } Member;

Member *g_list = NULL;
int g_count = 0, g_cap = 0;

int ensure_capacity(int need) {
    if (need <= g_cap) return 1;
    int new_cap = g_cap == 0 ? 4 : g_cap * 2;
    while (new_cap < need) new_cap *= 2;
    Member *tmp = (Member *)realloc(g_list, (size_t)new_cap * sizeof(*g_list));
    if (tmp == NULL) return 0;      /* 失败时原 g_list 仍有效 */
    g_list = tmp;
    g_cap = new_cap;
    return 1;
}

int main(void) {
    if (!ensure_capacity(1)) return 1;
    g_list[0] = (Member){"李小明", "20260101", 88.5};
    g_count = 1;
    printf("%s %.1f\n", g_list[0].name, g_list[0].score);
    free(g_list);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "key",
                "title": "C99 复合字面量与动态扩容",
                "items": [
                    "(Member){\"李小明\", \"20260101\", 88.5} 是 C99 起的复合字面量，可整体给结构体赋值。",
                    "realloc 一定要用临时指针接收，成功后再替换原指针；失败时旧内存仍可安全 free。",
                ],
            },
        },
        {
            "h": "12.6 查询、修改与删除模块：按学号定位",
            "p": [
                "三个模块共享一个查找函数 int find_by_id(const char *id)：遍历 g_list，用 strcmp(g_list[i].id, id) == 0 找到匹配下标并返回，未找到返回 -1。把公共查找逻辑抽成一个函数，可避免三处重复遍历和不一致。",
                "修改成绩：先查学号，再读取新成绩并校验 0～100，更新 g_list[pos].score。删除成员：找到下标 pos 后，从 pos+1 到 g_count-1 依次把后一条记录前移一位（g_list[i-1] = g_list[i]），最后 g_count--，无需释放单个元素，因为整块动态数组仍由 g_list 管理。",
                "删除后数组容量不缩容，方便后续继续添加；程序退出时统一 free(g_list) 一次即可，既简单又不会泄漏。",
            ],
            "codes": [
                {
                    "cap": "例 12-5　delete_member.c：删除函数的元素前移逻辑",
                    "src": r'''#include <stdio.h>
#include <string.h>

typedef struct { char name[20]; char id[16]; double score; } Member;

int find_by_id(const Member a[], int n, const char *id) {
    for (int i = 0; i < n; i++) {
        if (strcmp(a[i].id, id) == 0) return i;
    }
    return -1;
}
int delete_by_id(Member a[], int *n, const char *id) {
    int pos = find_by_id(a, *n, id);
    if (pos < 0) return 0;
    for (int i = pos + 1; i < *n; i++) {
        a[i - 1] = a[i];          /* 后续记录整体前移一位 */
    }
    (*n)--;
    return 1;
}

int main(void) {
    Member a[3] = {{"甲", "001", 80}, {"乙", "002", 90}, {"丙", "003", 70}};
    int n = 3;
    if (delete_by_id(a, &n, "002")) {
        printf("删除成功，剩余 %d 人：", n);
        for (int i = 0; i < n; i++) printf("%s ", a[i].name);
        printf("\n");
    }
    return 0;
}''',
                },
            ],
        },
        {
            "h": "12.7 排序、统计与持久化：让数据产生价值",
            "p": [
                "排序模块按成绩降序冒泡，交换整条 Member 记录，保证姓名、学号、成绩同步移动；也可用标准库 qsort 配合比较函数，代码更简洁，课程要求先掌握冒泡再了解 qsort。",
                "统计模块遍历一次数组，同时累加总分、记录最高/最低分、统计及格人数，输出平均分与及格率；当 count == 0 时直接提示「无数据」，避免 sum / 0。",
                "持久化用第 11 章的 save_file / load_file：每行一条记录，字段按「姓名 学号 成绩」用空格分隔；启动时自动 load_file 可恢复上次数据，退出前可手动保存。读写格式必须与注释中的约定严格一致。",
            ],
            "codes": [
                {
                    "cap": "例 12-6　sort_stats.c：排序与统计函数（可直接嵌入项目）",
                    "src": r'''#include <stdio.h>

typedef struct { char name[20]; char id[16]; double score; } Member;

void sort_desc(Member a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (a[j].score < a[j + 1].score) {
                Member t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
            }
        }
    }
}
void show_stats(const Member a[], int n) {
    if (n <= 0) { printf("暂无成绩数据。\n"); return; }
    double sum = 0.0, max = a[0].score, min = a[0].score;
    int pass = 0;
    for (int i = 0; i < n; i++) {
        sum += a[i].score;
        if (a[i].score > max) max = a[i].score;
        if (a[i].score < min) min = a[i].score;
        if (a[i].score >= 60.0) pass++;
    }
    printf("人数 %d，平均 %.2f，最高 %.1f，最低 %.1f，及格率 %.1f%%\n",
           n, sum / n, max, min, (double)pass / n * 100.0);
}

int main(void) {
    Member a[3] = {{"甲", "001", 80}, {"乙", "002", 92}, {"丙", "003", 70}};
    sort_desc(a, 3);
    show_stats(a, 3);
    for (int i = 0; i < 3; i++) printf("%s %.1f\n", a[i].name, a[i].score);
    return 0;
}''',
                },
            ],
        },
        {
            "h": "12.8 综合项目完整参考实现（单文件版，C11）",
            "p": [
                "下面给出把 8 个模块整合在一起的完整单文件版本，可直接保存为 app.c 并用 gcc -std=c11 -Wall -Wextra app.c -o app.exe 编译运行。它综合运用结构体、动态内存、函数模块化、字符串比较、循环与文件读写，是全书知识的收官检验。",
                "学习建议：先自己按 12.4～12.7 分模块实现，卡住时再对照参考代码；不要直接复制运行。完成单文件版后，可进一步把函数原型抽到 members.h、实现拆到 members.c、菜单留在 main.c，升级为第 8 章的多文件工程。",
                "验收时按 100 分清单逐项核对：编译零警告（20 分）、添加与显示（15 分）、查询修改删除（20 分）、排序统计（15 分）、文件保存加载（15 分）、输入与内存安全（10 分）、代码规范与注释（5 分）。",
            ],
            "codes": [
                {
                    "cap": "例 12-7　app.c：学生成绩管理系统完整参考实现（C11 / GCC）",
                    "src": r'''#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define DATA_FILE "members.txt"

typedef struct {
    char name[20];
    char id[16];
    double score;
} Member;

static Member *g_list = NULL;
static int g_count = 0, g_cap = 0;

/* 确保至少能容纳 need 条记录 */
static int ensure_capacity(int need) {
    if (need <= g_cap) return 1;
    int new_cap = g_cap == 0 ? 4 : g_cap * 2;
    while (new_cap < need) new_cap *= 2;
    Member *tmp = (Member *)realloc(g_list, (size_t)new_cap * sizeof(*g_list));
    if (tmp == NULL) return 0;
    g_list = tmp;
    g_cap = new_cap;
    return 1;
}
/* 按学号查找，返回下标；未找到返回 -1 */
static int find_by_id(const char *id) {
    for (int i = 0; i < g_count; i++) {
        if (strcmp(g_list[i].id, id) == 0) return i;
    }
    return -1;
}
static void add_member(void) {
    Member m;
    if (!ensure_capacity(g_count + 1)) { printf("内存不足。\n"); return; }
    printf("姓名 学号 成绩(0-100)：");
    if (scanf("%19s %15s %lf", m.name, m.id, &m.score) != 3 ||
        m.score < 0 || m.score > 100) {
        printf("输入无效。\n");
        return;
    }
    if (find_by_id(m.id) >= 0) { printf("该学号已存在。\n"); return; }
    g_list[g_count++] = m;
    printf("添加成功，当前 %d 人。\n", g_count);
}
static void show_all(void) {
    if (g_count == 0) { printf("暂无成员数据。\n"); return; }
    printf("\n%-10s %-14s %8s\n", "姓名", "学号", "成绩");
    printf("-------------------------------------\n");
    for (int i = 0; i < g_count; i++) {
        printf("%-10s %-14s %8.1f\n", g_list[i].name, g_list[i].id, g_list[i].score);
    }
}
static void query_member(void) {
    char id[16];
    printf("输入学号：");
    if (scanf("%15s", id) != 1) return;
    int pos = find_by_id(id);
    if (pos < 0) { printf("未找到该学号。\n"); return; }
    printf("%s（%s）：%.1f 分\n", g_list[pos].name, id, g_list[pos].score);
}
static void modify_member(void) {
    char id[16];
    double score;
    printf("输入学号与新成绩：");
    if (scanf("%15s %lf", id, &score) != 2 || score < 0 || score > 100) {
        printf("输入无效。\n");
        return;
    }
    int pos = find_by_id(id);
    if (pos < 0) { printf("未找到该学号。\n"); return; }
    g_list[pos].score = score;
    printf("修改成功。\n");
}
static void delete_member(void) {
    char id[16];
    printf("输入要删除的学号：");
    if (scanf("%15s", id) != 1) return;
    int pos = find_by_id(id);
    if (pos < 0) { printf("未找到该学号。\n"); return; }
    for (int i = pos + 1; i < g_count; i++) g_list[i - 1] = g_list[i];
    g_count--;
    printf("删除成功，剩余 %d 人。\n", g_count);
}
static void sort_desc(void) {
    for (int i = 0; i < g_count - 1; i++) {
        for (int j = 0; j < g_count - 1 - i; j++) {
            if (g_list[j].score < g_list[j + 1].score) {
                Member t = g_list[j]; g_list[j] = g_list[j + 1]; g_list[j + 1] = t;
            }
        }
    }
    printf("已按成绩降序排列。\n");
}
static void show_stats(void) {
    if (g_count == 0) { printf("暂无成绩数据。\n"); return; }
    double sum = 0.0, max = g_list[0].score, min = g_list[0].score;
    int pass = 0;
    for (int i = 0; i < g_count; i++) {
        sum += g_list[i].score;
        if (g_list[i].score > max) max = g_list[i].score;
        if (g_list[i].score < min) min = g_list[i].score;
        if (g_list[i].score >= 60.0) pass++;
    }
    printf("人数 %d，平均 %.2f，最高 %.1f，最低 %.1f，及格率 %.1f%%\n",
           g_count, sum / g_count, max, min,
           (double)pass / g_count * 100.0);
}
static void save_file(void) {
    FILE *fp = fopen(DATA_FILE, "w");
    if (fp == NULL) { printf("保存失败：无法写入 %s\n", DATA_FILE); return; }
    for (int i = 0; i < g_count; i++) {
        fprintf(fp, "%19s %15s %.1f\n",
                g_list[i].name, g_list[i].id, g_list[i].score);
    }
    fclose(fp);
    printf("已保存 %d 条记录到 %s\n", g_count, DATA_FILE);
}
static void load_file(void) {
    FILE *fp = fopen(DATA_FILE, "r");
    if (fp == NULL) return;         /* 首次运行没有数据文件属正常情况 */
    g_count = 0;
    while (ensure_capacity(g_count + 1) &&
           fscanf(fp, "%19s %15s %lf",
                  g_list[g_count].name, g_list[g_count].id,
                  &g_list[g_count].score) == 3) {
        g_count++;
    }
    fclose(fp);
    printf("已加载 %d 条记录。\n", g_count);
}

int main(void) {
    int choice;
    load_file();
    for (;;) {
        printf("\n===== 青蓝社团成绩管理系统 =====\n");
        printf("1.添加  2.显示  3.查询  4.修改  5.删除\n");
        printf("6.排序  7.统计  8.保存  0.退出\n请选择：");
        if (scanf("%d", &choice) != 1) {
            printf("输入无效，请输入数字。\n");
            return 1;
        }
        switch (choice) {
            case 1: add_member();   break;
            case 2: show_all();     break;
            case 3: query_member(); break;
            case 4: modify_member();break;
            case 5: delete_member();break;
            case 6: sort_desc();    break;
            case 7: show_stats();   break;
            case 8: save_file();    break;
            case 0:
                free(g_list);
                g_list = NULL;
                printf("已释放内存，程序结束。\n");
                return 0;
            default:
                printf("无效选项，请输入 0-8。\n");
                break;
        }
    }
}''',
                },
            ],
            "faq": [
                ("为什么菜单循环用 for (;;) 而不是 while (1)？", "两者完全等价，都表示无限循环，靠 case 0 中的 return 0 退出；这里 return 同时触发 free 并结束程序，结构最清晰。"),
                ("输入字母导致 scanf 失败后为什么直接退出？", "示例采用「失败即安全退出」的简化策略；若要允许重试，可按第 3 章例 3-8 加上清空缓冲区与重试上限。"),
                ("怎样把它升级为多文件工程？", "把 Member 定义与 9 个函数原型放进 members.h，函数实现放进 members.c，main 与菜单留在 app.c；编译时执行 gcc -std=c11 -Wall app.c members.c -o app.exe。"),
            ],
        },
    ],
    "errors_extra": [
        {
            "msg": "菜单输入选项后程序直接退出 / 一直提示无效选项",
            "cause": "scanf(\"%d\") 读取失败后未处理缓冲区残留，或非数字字符不断留在输入流。",
            "fix": "检查 scanf 返回值；失败时用 while ((ch = getchar()) != '\\n' && ch != EOF) {} 清空本行并继续循环。",
        },
        {
            "msg": "删除成员后显示列表最后一条重复出现",
            "cause": "删除时只执行了 g_count--，没有把后续元素整体前移。",
            "fix": "从 pos+1 遍历到 g_count-1，执行 g_list[i-1] = g_list[i]，再把 g_count 减 1。",
        },
        {
            "msg": "程序退出时提示 free(): invalid pointer",
            "cause": "在循环中移动过 g_list 指针（如 g_list++），导致 free 的不是 malloc/realloc 返回的首地址。",
            "fix": "始终用下标 g_list[i] 访问，不修改 g_list 本身；必要时另存原始指针备份。",
        },
        {
            "msg": "保存后再加载，成绩变成 0 或记录数不对",
            "cause": "save_file 与 load_file 的格式串或字段顺序不一致，或加载时未检查 fscanf 返回值。",
            "fix": "读写共用同一格式 \"%19s %15s %lf\"；加载循环以 fscanf(...) == 3 为条件。",
        },
    ],
    "exercises": {
        "concept": [
            "为什么项目要同时维护 g_count（已用数量）与 g_cap（已分配容量），而不是只用一个？",
            "删除动态数组中间元素时，为什么需要把后续元素整体前移？能否只把 g_count 减 1？",
            "find_by_id 为什么返回下标而不是直接返回 Member？返回下标对修改与删除有什么好处？",
            "程序退出时 free(g_list) 一次是否足够？为什么不需要逐个释放每条记录？",
        ],
        "read": [
            "阅读例 12-5：若数组为 [甲(001), 乙(002), 丙(003)]，删除 002 后 a[0]、a[1] 分别是什么？n 是多少？",
            "在例 12-7 中，若 0 条数据时选择「7.统计」，会发生除零吗？程序如何防护？",
            "阅读 load_file：为什么文件不存在时直接 return 而不是报错退出？",
        ],
        "code": [
            {
                "q": "在完整参考实现基础上扩展功能：增加菜单项「9.按姓名模糊查找」（用 strstr 判断姓名是否包含输入的关键字），并输出所有匹配成员。",
                "hint": "需要 #include <string.h>；遍历 g_list，用 strstr(g_list[i].name, key) != NULL 判定匹配。",
                "ref": {
                    "cap": "参考代码　search_by_name.c：模糊查找函数（可嵌入项目）",
                    "src": r'''#include <stdio.h>
#include <string.h>

typedef struct { char name[20]; char id[16]; double score; } Member;

void search_by_name(const Member a[], int n, const char *key) {
    int hits = 0;
    for (int i = 0; i < n; i++) {
        if (strstr(a[i].name, key) != NULL) {
            printf("%-10s %-14s %.1f\n", a[i].name, a[i].id, a[i].score);
            hits++;
        }
    }
    if (hits == 0) printf("没有匹配的姓名。\n");
}

int main(void) {
    Member a[3] = {{"李小明", "001", 88.5},
                   {"张雨桐", "002", 92.0},
                   {"王浩然", "003", 76.5}};
    search_by_name(a, 3, "小");
    return 0;
}''',
                },
            },
        ],
    },
    "ai_extra": [
        "问架构：帮我为成绩管理系统补一个「按学号排序」菜单项，给出函数签名与调用位置，先不写完整代码。",
        "问审查：帮我审查这份综合项目代码在异常输入、文件失败与内存释放三方面的漏洞，逐条列出。",
        "问测试：为这个 8 功能菜单系统设计 12 条测试用例，覆盖正常、边界与非法输入。",
        "问重构：如何把单文件版拆成 members.h / members.c / app.c 三个文件？给出每个文件应包含的内容清单。",
    ],
    "summary_points": [
        "综合项目以 Member 结构体 + 动态数组为核心，用 count/capacity 管理容量，用菜单状态机组织交互。",
        "8 个功能模块各自独立，公共查找抽成 find_by_id，删除用元素前移，排序交换整条记录。",
        "文本持久化用 fprintf/fscanf 保持格式一致；启动加载、退出 free，全程检查输入与分配结果。",
        "用 100 分验收清单逐项自测，并尝试拆分为多文件工程，即完成从「会写语句」到「会做项目」的跨越。",
    ],
    "next": "恭喜完成全书 12 章！建议回看附件册速查表，并用综合项目参加课程结课验收。",
}
