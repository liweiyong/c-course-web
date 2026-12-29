# -*- coding: utf-8 -*-
"""第 7–9 章扩充教材数据（零基础分层精讲）。"""

EXPAND = {}

EXPAND[7] = {
    "goals_extra": {
        "知识": ["说明函数原型、定义与调用三者关系及值传递的本质", "区分局部变量、全局变量与 static 局部变量的生命周期"],
        "能力": ["把较长程序拆成职责单一的函数并正确设计参数与返回值", "写出带基线条件与递推关系的递归函数并评估栈风险"],
        "素养": ["坚持「一个函数只做一件事」，函数体控制在可读范围内", "为函数写清输入约定、输出约定与失败处理方式"],
    },
    "map_extra": [
        ("第四组 · 函数定义", ["返回类型 + 函数名 + 形参表", "函数原型与头文件声明", "return 与 void", "先声明后调用"]),
        ("第五组 · 参数与作用域", ["值传递：形参是副本", "数组名作参数退化为指针", "局部变量 / 全局变量", "static 延长生命周期"]),
        ("第六组 · 递归与模块化", ["基线条件 + 递推关系", "栈帧与递归深度", "高内聚低耦合", "函数库封装"]),
    ],
    "sections": [
        {
            "h": "7.4 函数定义三要素与原型声明",
            "p": [
                "函数的一般形式是「返回类型 函数名(形参列表) { 函数体 }」。返回类型说明调用后交回什么类型的值，不返回值写 void；形参列表写明调用者需要传入哪些数据及其类型，无参数写 void；函数体用 return 表达式; 交回结果，void 函数可写 return; 或省略。",
                "C 要求「先声明、后使用」。若函数定义在 main 之后，就必须在 main 之前写一条函数原型（声明），形式如 double average(double sum, int count); —— 末尾有分号、没有函数体。原型让编译器在调用点就知道参数个数与类型，从而做类型检查。",
                "把函数原型集中放进 .h 头文件、把函数定义放进同名 .c 源文件，是 C 工程的标准组织方式。main 所在文件只需 #include \"scores.h\" 即可调用库函数，不必关心实现细节。",
            ],
            "codes": [
                {
                    "cap": "例 7-4　proto.c：函数原型在前、定义在后",
                    "src": r'''#include <stdio.h>

/* 函数原型：告诉编译器有哪些函数可用 */
double average(double sum, int count);
int max_of_two(int a, int b);

int main(void) {
    double avg = average(355.0, 4);
    int best = max_of_two(88, 92);
    printf("平均 %.2f，较高分 %d\n", avg, best);
    return 0;
}

/* 函数定义 */
double average(double sum, int count) {
    if (count <= 0) return 0.0;      /* 防御性处理：避免除零 */
    return sum / count;
}
int max_of_two(int a, int b) {
    return a > b ? a : b;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "原型与定义必须完全一致",
                "items": [
                    "返回类型、函数名、参数个数与类型必须一致，否则链接器会报 undefined reference 或产生未定义行为。",
                    "形参名可以不同（如原型写 int a、定义写 int x），但类型不能不同。",
                    "无参函数原型写 int foo(void);，不要写 int foo(); —— 后者在旧 C 标准中表示「参数未指定」，会放过错误调用。",
                ],
            },
        },
        {
            "h": "7.5 值传递的本质：形参是实参的一份副本",
            "p": [
                "C 的函数调用一律是「值传递」：调用时把实参的值复制一份放进形参变量，函数内修改形参不会影响调用者的实参。内存视角上，实参与形参位于两个不同的栈帧、占据不同地址；操作视角上，在函数里写 a = 100 只改了副本。",
                "初学者常写 void swap(int a, int b) 试图交换两个外部变量，结果毫无效果。要真正修改调用者的数据，必须传入变量的地址（指针），在函数内用 *pa 与 *pb 解引用交换——这正是第 9 章的核心内容。",
                "数组作参数时情况特殊：数组名在表达式中代表首元素地址，传入函数的是这个地址的副本，因此函数内可以通过 a[i] 修改原数组元素。它仍是值传递，只不过「传递的值」是地址。",
            ],
            "codes": [
                {
                    "cap": "例 7-5　pass_by_value.c：值传递与数组传参对照",
                    "src": r'''#include <stdio.h>

void bad_swap(int a, int b) {
    int t = a; a = b; b = t;          /* 只交换副本，外部无变化 */
}
void double_all(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        arr[i] *= 2;                  /* 通过地址修改原数组 */
    }
}

int main(void) {
    int x = 3, y = 8;
    int a[3] = {1, 2, 3};
    bad_swap(x, y);
    printf("值传递后：x=%d, y=%d（未被交换）\n", x, y);
    double_all(a, 3);
    printf("数组传参后：%d %d %d（原数组已改变）\n", a[0], a[1], a[2]);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "key",
                "title": "内存视角 · 类型视角 · 操作视角",
                "items": [
                    "内存视角：普通实参传值，栈上新建副本；数组传首地址，函数与调用者指向同一块数组内存。",
                    "类型视角：void f(int a[]) 的形参实际类型是 int *a，sizeof(a) 得到的是指针大小而非数组总字节。",
                    "操作视角：想让函数改外部普通变量 → 传地址；只读不写 → 尽量加 const 保护。",
                ],
            },
        },
        {
            "h": "7.6 返回值与「一个函数返回多个结果」",
            "p": [
                "return 只能交回一个值，且返回类型必须与表达式类型兼容（必要时发生隐式转换）。return 执行后函数立即结束，其后的语句不再执行； void 函数不能 return 具体数值。",
                "当业务需要同时交回多个结果（例如统计时既要平均分又要最高分），有三种做法：① 用结构体打包返回一个整体（第 10 章）；② 通过指针参数作为「输出参数」写回多个值（第 9 章）；③ 拆成多个职责单一的函数分别求解。零基础阶段推荐第 ③ 种，代码最清晰。",
                "错误码也是常见的返回设计：返回 int 表示状态（0 成功，非 0 失败），结果通过输出参数带回。课程约定：函数被要求返回 double 表示数值时，用 -1.0 这类哨兵需谨慎，最好由调用方先保证输入合法。",
            ],
            "codes": [
                {
                    "cap": "例 7-6　multi_result.c：拆分职责返回多个统计指标",
                    "src": r'''#include <stdio.h>

double max_of(const double a[], int n) {
    double m = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] > m) m = a[i];
    }
    return m;
}
double min_of(const double a[], int n) {
    double m = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] < m) m = a[i];
    }
    return m;
}
double avg_of(const double a[], int n) {
    double sum = 0.0;
    for (int i = 0; i < n; i++) sum += a[i];
    return sum / n;
}

int main(void) {
    double s[4] = {88.5, 92.0, 76.5, 81.0};
    printf("最高 %.1f，最低 %.1f，平均 %.2f\n",
           max_of(s, 4), min_of(s, 4), avg_of(s, 4));
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "note",
                "title": "const 形参的含义",
                "items": [
                    "const double a[] 表示函数承诺不修改数组内容，调用方可以放心传入只读数据。",
                    "这是良好的接口约定，编译器会在函数内误写 a[i] = ... 时报错。",
                ],
            },
        },
        {
            "h": "7.7 作用域、生命周期与 static 局部变量",
            "p": [
                "作用域指「名字在哪段代码内可见」，生命周期指「变量在内存里存活多久」，两者不要混淆。函数内声明的局部变量作用域仅限于该函数，生命周期从执行到声明处开始、到函数返回时结束，每次调用都重新创建。",
                "在所有函数之外声明的是全局变量，作用域从声明处到文件末尾，生命周期贯穿整个程序运行期，未初始化时自动置 0。过度使用全局变量会让函数之间产生隐式耦合，难以排查「谁改了这个值」，课程要求能用参数传递就不用全局变量。",
                "用 static 修饰局部变量可延长其生命周期到程序结束，但作用域仍局限于函数内部；它只在第一次执行到声明时初始化一次，之后调用保留上次的值，常用于「统计函数被调用了多少次」。用 static 修饰全局变量或函数则限制其链接范围为当前源文件。",
            ],
            "codes": [
                {
                    "cap": "例 7-7　storage.c：局部变量、static 局部变量与全局变量",
                    "src": r'''#include <stdio.h>

int global_counter = 0;      /* 全局变量，未初始化自动为 0 */

void demo_local(void) {
    int n = 0;                /* 每次调用重新创建并初始化为 0 */
    static int s = 0;         /* 只初始化一次，调用间保留值 */
    n++;
    s++;
    global_counter++;
    printf("局部 n=%d，static s=%d，全局=%d\n", n, s, global_counter);
}

int main(void) {
    for (int i = 0; i < 3; i++) demo_local();
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "绝不要返回局部变量的地址",
                "items": [
                    "int *bad(void) { int x = 10; return &x; } 中 x 在函数返回后栈帧失效，返回的是悬空指针，解引用属于未定义行为。",
                    "若必须让内存活到函数外，用 static 局部变量、由调用方提供缓冲区，或第 9 章的 malloc 动态分配。",
                ],
            },
        },
        {
            "h": "7.8 递归：自己调用自己，但必须有出口",
            "p": [
                "函数直接或间接调用自身称为递归（recursion）。一个正确的递归必须包含两部分：基线条件（终止情形，不再递归）与递推关系（把问题化为规模更小的同类问题）。缺少基线条件或参数没有向基线靠近，就会无限递归，最终耗尽栈空间导致栈溢出崩溃。",
                "以阶乘为例：n! = n × (n-1)!，基线条件是 0! = 1 或 1! = 1。每次调用都会在栈上新建一份栈帧保存本层参数与局部变量，因此递归深度受栈大小限制；计算 fib(40) 这类简单递归会重复计算大量子问题，效率极低。",
                "能用循环直白解决的问题优先用循环；递归适合树形结构、分治算法等天然递归问题。初学阶段重点是能 tracing（手工追踪）3～4 层递归调用，理解「每层各自拥有一份独立形参」。",
            ],
            "codes": [
                {
                    "cap": "例 7-8　recursion.c：阶乘递归与调用追踪",
                    "src": r'''#include <stdio.h>

long long fact(int n) {
    if (n <= 1) return 1;             /* 基线条件 */
    return (long long)n * fact(n - 1); /* 递推关系，规模减 1 */
}

int main(void) {
    for (int i = 1; i <= 10; i++) {
        printf("%d! = %lld\n", i, fact(i));
    }
    return 0;
}''',
                },
            ],
            "faq": [
                ("为什么递归函数每层变量不会互相覆盖？", "每次函数调用都会获得独立的栈帧，形参和局部变量各自保存在自己的栈帧里。只有上一层 return 后，它的栈帧才被释放。"),
                ("递归和循环可以互相转换吗？", "理论上可以。循环通常更省栈空间、性能更好；递归在表达树形/分治问题时结构更自然。工程上若递归深度不可控，应改写为循环或显式栈。"),
            ],
        },
        {
            "h": "7.9 模块化实战：把成绩统计拆成可复用函数库",
            "p": [
                "现在把第 5 章的批量统计程序重构成模块化版本：输入与校验由 main 负责，平均分、及格率、等级判定各自封装成独立函数，每个函数职责单一、可单独测试，也能被后续章节直接复用。",
                "模块的边界设计遵循「高内聚、低耦合」：统计函数只接收数组与长度，不自己 scanf、也不自己 printf，输入输出的职责留在 main。这样换一个数据源（例如第 11 章从文件读入）时，统计函数一行都不用改。",
                "实际工程中把函数原型放入 scores.h、实现放入 scores.c、main 放入 main.c，三个文件分别编译后链接。本例为单文件演示，第 8 章将给出多文件版本。",
            ],
            "codes": [
                {
                    "cap": "例 7-9　modular_stats.c：职责分离的模块化成绩统计（C11）",
                    "src": r'''#include <stdio.h>

#define MAX_N 50

double calc_avg(const double a[], int n);
double calc_pass_rate(const double a[], int n);
const char *grade_text(double s);

int main(void) {
    double scores[MAX_N];
    int n;
    printf("人数(1-%d)：", MAX_N);
    if (scanf("%d", &n) != 1 || n < 1 || n > MAX_N) return 1;
    for (int i = 0; i < n; i++) {
        printf("第 %d 位成绩：", i + 1);
        if (scanf("%lf", &scores[i]) != 1 || scores[i] < 0 || scores[i] > 100) return 1;
    }
    printf("平均 %.2f，及格率 %.1f%%\n",
           calc_avg(scores, n), calc_pass_rate(scores, n));
    for (int i = 0; i < n; i++) {
        printf("第 %d 位：%.1f（%s）\n", i + 1, scores[i], grade_text(scores[i]));
    }
    return 0;
}

double calc_avg(const double a[], int n) {
    double sum = 0.0;
    for (int i = 0; i < n; i++) sum += a[i];
    return sum / n;
}
double calc_pass_rate(const double a[], int n) {
    int pass = 0;
    for (int i = 0; i < n; i++) if (a[i] >= 60) pass++;
    return (double)pass / n * 100.0;
}
const char *grade_text(double s) {
    if (s >= 90) return "优秀";
    if (s >= 75) return "良好";
    if (s >= 60) return "及格";
    return "不及格";
}''',
                },
            ],
        },
    ],
    "errors_extra": [
        {
            "msg": "implicit declaration of function 'xxx' [-Wimplicit-function-declaration]",
            "cause": "函数定义在调用之后，且调用前没有写函数原型或包含声明它的头文件。",
            "fix": "在调用之前补上函数原型，或 #include 对应头文件；C99 起隐式声明已被禁止，C11 下属于错误/严重警告。",
        },
        {
            "msg": "undefined reference to `xxx' / collect2.exe: error: ld returned 1 exit status",
            "cause": "只有函数声明或原型，没有对应的函数定义；或多文件编译时漏加了某个 .c 文件。",
            "fix": "检查函数定义名是否拼写一致；多文件编译时把所有 .c 文件一起传给 gcc。",
        },
        {
            "msg": "warning: 'return' with a value, in function returning void",
            "cause": "void 函数里写了 return 表达式;。",
            "fix": "void 函数直接写 return; 或省略；需要返回值必须把返回类型改为对应类型。",
        },
        {
            "msg": "程序运行结果完全没变，调用 swap 后两个变量依旧原值",
            "cause": "普通变量按值传递，形参只是副本，函数内交换不影响实参。",
            "fix": "把函数改为接收指针参数 void swap(int *a, int *b)，调用时传 &x, &y（详见第 9 章）。",
        },
    ],
    "exercises": {
        "concept": [
            "函数原型与函数定义有什么区别？为什么调用在前、定义在后时必须写原型？",
            "C 语言的参数传递是值传递还是引用传递？为什么数组作参数能修改原数组元素？",
            "局部变量与 static 局部变量在作用域和生命周期上有何不同？",
            "递归函数缺少基线条件会发生什么？栈帧为什么不能被无限创建？",
        ],
        "read": [
            "int f(int n) { if (n <= 1) return 1; return n * f(n-1); } 求 f(5) 的值，并写出调用展开过程。",
            "void inc(int x) { x++; } int main(void){ int a=1; inc(a); printf(\"%d\", a); } 输出什么？",
            "阅读例 7-7，三次调用 demo_local() 后 n、s、global_counter 分别为多少？",
        ],
        "code": [
            {
                "q": "编写程序 func_lib.c：定义 is_leap(int year) 判断闰年（能被 4 整除且不能被 100 整除，或能被 400 整除），并在 main 中输出 2000、2024、2100 是否为闰年。",
                "hint": "返回 int（1 表示闰年、0 表示平年），条件写成 (year % 4 == 0 && year % 100 != 0) || year % 400 == 0。",
                "ref": {
                    "cap": "参考代码　func_lib.c（C11）",
                    "src": r'''#include <stdio.h>

int is_leap(int year) {
    return (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0);
}

int main(void) {
    int years[3] = {2000, 2024, 2100};
    for (int i = 0; i < 3; i++) {
        printf("%d 年：%s\n", years[i], is_leap(years[i]) ? "闰年" : "平年");
    }
    return 0;
}''',
                },
            },
            {
                "q": "编写程序 count_calls.c：用 static 局部变量记录函数被调用的次数，在 main 中连续调用 5 次并打印每次的累计计数。",
                "hint": "函数内 static int count = 0; count++; return count;",
                "ref": {
                    "cap": "参考代码　count_calls.c（C11）",
                    "src": r'''#include <stdio.h>

int call_times(void) {
    static int count = 0;
    count++;
    return count;
}

int main(void) {
    for (int i = 0; i < 5; i++) {
        printf("第 %d 次调用，累计 %d\n", i + 1, call_times());
    }
    return 0;
}''',
                },
            },
        ],
    },
    "ai_extra": [
        "问设计：帮我把这段 80 行的 main 函数拆成 3～4 个职责单一的函数，只给拆分方案不要写代码。",
        "问内存：为什么我写的 swap(int a, int b) 没有效果？请用栈帧的角度解释。",
        "问递归：帮我追踪 fib(5) 的调用树，统计重复计算了几次 fib(2)。",
        "问接口：这个函数应该返回 int 错误码还是 double 结果？帮我分析两种设计的取舍。",
    ],
    "summary_points": [
        "函数三要素：返回类型、形参列表、函数体；调用前需有原型或头文件声明。",
        "普通参数值传递（形参是副本），数组传首地址因此可以修改原数组。",
        "局部变量每次调用重建，static 局部变量只初始化一次并跨调用保留值；少用全局变量。",
        "递归必须包含基线条件与向基线逼近的递推关系；模块化设计让统计逻辑与输入输出解耦。",
    ],
    "next": "第 8 章把模块化推进到工程层面：头文件保护、宏定义、条件编译与多文件构建。",
}

EXPAND[8] = {
    "goals_extra": {
        "知识": ["区分 #include <...> 与 #include \"...\" 的搜索路径差异", "说明头文件保护、条件编译与 extern 声明的作用"],
        "能力": ["编写带防重复包含保护的头文件并组织多文件工程", "使用 DEBUG 宏控制调试输出，避免发布版残留打印"],
        "素养": ["把配置常量集中到 config.h，把声明放 .h、实现放 .c", "理解宏的文本替换本质，警惕带副作用的宏参数"],
    },
    "map_extra": [
        ("第四组 · 文件包含", ["#include <stdio.h> 系统路径", "#include \"scores.h\" 先找本地", "头文件保护 #ifndef", "循环包含防护"]),
        ("第五组 · 宏与条件编译", ["对象宏 #define", "函数宏与括号", "do{...}while(0)", "#ifdef / #if / #elif"]),
        ("第六组 · 工程组织", ["config.h 集中配置", "scores.h 声明", "scores.c 实现", "多文件 gcc 编译"]),
    ],
    "sections": [
        {
            "h": "8.4 #include 与头文件保护：防止重复定义",
            "p": [
                "预处理指令 #include 把指定文件的全部内容「原样粘贴」到当前位置。尖括号形式 #include <stdio.h> 先到编译器系统头文件目录查找；双引号形式 #include \"scores.h\" 先到当前源文件所在目录查找，找不到再查系统路径。因此自己写的头文件用双引号，标准库头文件用尖括号。",
                "如果一个 .c 文件通过两条路径间接包含了同一个头文件两次，头文件中若有 struct 定义或全局变量定义，就会触发「重复定义」错误。头文件保护（include guard）用 #ifndef / #define / #endif 包住整个头文件内容，第一次包含时定义保护宏，第二次遇到 #ifndef 便直接跳过。",
                "现代编译器也支持 #pragma once，写法更短，但 #ifndef 是 C 标准方式、可移植性最好，课程推荐掌握标准写法。注意保护宏名应唯一，通常用「文件名大写_下划线_H」。",
            ],
            "codes": [
                {
                    "cap": "例 8-4　scores.h：带头文件保护的标准写法",
                    "src": r'''#ifndef SCORES_H
#define SCORES_H

#define MAX_MEMBERS 50
#define PASS_LINE 60.0

/* 仅放函数原型，不放函数实现 */
double calc_avg(const double a[], int n);
double calc_pass_rate(const double a[], int n);
const char *grade_text(double s);

#endif /* SCORES_H */''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "头文件里应该放什么、不该放什么",
                "items": [
                    "适合放：函数原型、宏定义、typedef、struct 类型定义、extern 变量声明。",
                    "不该放：普通函数定义、已初始化的全局变量定义。它们放 .c 里，否则多个源文件各自包含后会产生重复定义。",
                    "例外：头文件中的 static inline 函数或 const 常量可按特定规则使用，初学阶段先严格遵守上面的分工。",
                ],
            },
        },
        {
            "h": "8.5 #define 宏进阶：文本替换不是函数调用",
            "p": [
                "宏在预处理阶段做纯文本替换，没有类型检查、不占栈帧、也没有「参数只求值一次」的保证。对象宏如 #define MAX_MEMBERS 50 适合定义数组容量与编译开关；函数宏如 #define SQUARE(x) ((x) * (x)) 在简单常量上可用，但传入 i++ 这类带副作用的表达式时，x 会被展开两次，导致 i 自增两次。",
                "写函数宏时，每个参数以及整个展开式都要用括号包起来，避免与外层运算符结合改变优先级。例如 #define MAX(a,b) ((a) > (b) ? (a) : (b)) 若少了内层括号，MAX(1+2, 4) 会出错。",
                "需要执行多条语句的宏，用 do { ... } while (0) 包裹，这样在 if (cond) MACRO(); else ... 中展开后仍是一条完整语句，不会把 else 错配给宏内部的 if。现代 C 中，带类型的常量优先用 const 或 enum，需要类型安全的逻辑优先用 static inline 函数。",
            ],
            "codes": [
                {
                    "cap": "例 8-5　macro.c：宏括号、副作用陷阱与 do-while(0)",
                    "src": r'''#include <stdio.h>

#define SQUARE(x) ((x) * (x))
#define LOG(msg) do { printf("[LOG] %s\n", (msg)); } while (0)

int main(void) {
    int i = 3;
    printf("SQUARE(1+2) = %d\n", SQUARE(1 + 2));
    printf("SQUARE(i) = %d，i = %d\n", SQUARE(i), i);
    /* 若写 SQUARE(i++)，i 会被自增两次，属于典型宏陷阱 */
    if (i > 0)
        LOG("正常范围");
    else
        LOG("异常范围");
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "key",
                "title": "宏 / const / enum / inline 的选择口诀",
                "items": [
                    "纯数值常量：const double PASS = 60.0;（有类型、可调试）。",
                    "数组容量、条件编译开关：#define MAX_N 50（编译期常量）。",
                    "一组相关整数常量：enum { PASS = 60, GOOD = 75, EXCELLENT = 90 };。",
                    "需要多次执行的小逻辑：static inline 函数，避免宏的副作用风险。",
                ],
            },
        },
        {
            "h": "8.6 条件编译：一份代码适配调试与多平台",
            "p": [
                "条件编译让预处理器根据宏是否定义，决定哪些代码真正进入编译。#ifdef DEBUG / #endif 是最常用的调试开关：开发时编译命令加 -DDEBUG，程序会打印详细中间值；发布时去掉该参数，调试语句在预处理阶段就被删除，不会拖慢运行速度。",
                "#if 可进行常量表达式判断，如 #if defined(_WIN32) 针对 Windows 平台、#elif defined(__linux__) 针对 Linux，从而处理路径分隔符或控制台编码等平台差异。注意 #if 后面必须是编译期常量，不能写变量。",
                "与用 if (debug) printf(...) 相比，条件编译的特点是「不满足的分支根本不参与编译」，适合平台差异代码和调试日志；运行期才决定的分支仍应使用普通 if。",
            ],
            "codes": [
                {
                    "cap": "例 8-6　debug_switch.c：用 -DDEBUG 打开调试输出",
                    "src": r'''#include <stdio.h>

double calc_avg(const double a[], int n) {
    double sum = 0.0;
    for (int i = 0; i < n; i++) {
        sum += a[i];
#ifdef DEBUG
        printf("[DEBUG] i=%d, a[i]=%.2f, sum=%.2f\n", i, a[i], sum);
#endif
    }
    return sum / n;
}

int main(void) {
    double s[3] = {88.0, 92.0, 76.0};
    printf("平均：%.2f\n", calc_avg(s, 3));
    return 0;
}
/* 调试版：gcc -std=c11 -DDEBUG debug_switch.c -o debug.exe
   发布版：gcc -std=c11 debug_switch.c -o release.exe */''',
                },
            ],
        },
        {
            "h": "8.7 多文件工程组织与 extern 链接",
            "p": [
                "当程序超过几百行，应按职责拆成多个 .c 文件，每个 .c 配一个同名 .h 头文件。例如 scores.c 只放统计函数实现，scores.h 放其原型与相关常量，main.c 包含 scores.h 后调用。编译时把两个 .c 文件一起交给 gcc：gcc -std=c11 -Wall main.c scores.c -o app.exe。",
                "如果多个源文件需要共享同一个全局变量，正确做法是：在一个 .c 里定义一次 int g_count = 0;，在其他需要访问的 .c 里用 extern int g_count; 声明「这个变量在别处定义」。extern 只是声明，不分配内存；定义只能有一次，否则链接时报 multiple definition。",
                "项目目录建议按 src/、include/、bin/ 分放源文件、头文件与可执行文件，使用 -Iinclude 指定头文件搜索路径。头文件之间互相 #include 形成环时，靠头文件保护即可避免无限展开，但更好的设计是前置声明（如 struct Member;）打破循环依赖。",
            ],
            "codes": [
                {
                    "cap": "例 8-7　多文件编译命令（main.c 与 scores.c 同目录）",
                    "src": r'''gcc -std=c11 -Wall -Wextra main.c scores.c -o app.exe
app.exe

# 若头文件放在 include/ 目录：
gcc -std=c11 -Wall -Iinclude src/main.c src/scores.c -o bin/app.exe''',
                },
            ],
            "faq": [
                ("为什么把函数定义放进 .h 会报 multiple definition？", "每个 #include 该头文件的 .c 都会得到一份函数定义，链接时多个目标文件各有一份同名实现，链接器无法决定用哪一份。定义放 .c、原型放 .h 即可解决。"),
                ("extern int x; 与 int x; 有什么区别？", "extern int x; 是声明，说明 x 在别的文件定义，本文件不分配存储；int x; 是定义，会实际分配内存（在文件作用域还默认初始化为 0）。"),
            ],
        },
        {
            "h": "8.8 工程实战：社团成绩统计四文件结构",
            "p": [
                "综合本节内容，把成绩统计拆成四个文件：config.h 集中配置容量与及格线；scores.h 放头文件保护与函数原型；scores.c 实现统计函数；main.c 负责输入输出并调用。四者配合构成可维护、可复用、可单独编译检查的小型工程。",
                "注意职责边界：config.h 只放常量，main.c 不直接写 50 或 60，全部引用宏名；需要修改及格线时只改 config.h 一处。这正是「配置与逻辑分离」的工程思想。",
                "下面给出四个文件的完整内容，可分别保存后用示例中的 gcc 命令一次编译运行；这也是第 12 章综合项目多文件架构的雏形。",
            ],
            "codes": [
                {
                    "cap": "例 8-8-1　config.h：集中配置",
                    "src": r'''#ifndef CONFIG_H
#define CONFIG_H

#define MAX_MEMBERS 50
#define PASS_LINE   60.0
#define GOOD_LINE   75.0
#define EXCELLENT_LINE 90.0

#endif''',
                },
                {
                    "cap": "例 8-8-2　scores.h：模块接口声明",
                    "src": r'''#ifndef SCORES_H
#define SCORES_H

#include "config.h"

double calc_avg(const double a[], int n);
double calc_pass_rate(const double a[], int n);
const char *grade_text(double s);

#endif''',
                },
                {
                    "cap": "例 8-8-3　scores.c：统计逻辑实现",
                    "src": r'''#include "scores.h"

double calc_avg(const double a[], int n) {
    double sum = 0.0;
    for (int i = 0; i < n; i++) sum += a[i];
    return sum / n;
}
double calc_pass_rate(const double a[], int n) {
    int pass = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] >= PASS_LINE) pass++;
    }
    return (double)pass / n * 100.0;
}
const char *grade_text(double s) {
    if (s >= EXCELLENT_LINE) return "优秀";
    if (s >= GOOD_LINE)      return "良好";
    if (s >= PASS_LINE)      return "及格";
    return "不及格";
}''',
                },
                {
                    "cap": "例 8-8-4　main.c：交互入口（编译：gcc -std=c11 -Wall main.c scores.c -o app.exe）",
                    "src": r'''#include <stdio.h>
#include "scores.h"

int main(void) {
    double scores[MAX_MEMBERS];
    int n;
    printf("成员人数(1-%d)：", MAX_MEMBERS);
    if (scanf("%d", &n) != 1 || n < 1 || n > MAX_MEMBERS) return 1;
    for (int i = 0; i < n; i++) {
        printf("第 %d 位成绩：", i + 1);
        if (scanf("%lf", &scores[i]) != 1 ||
            scores[i] < 0 || scores[i] > 100) return 1;
    }
    printf("平均 %.2f，及格率 %.1f%%\n",
           calc_avg(scores, n), calc_pass_rate(scores, n));
    for (int i = 0; i < n; i++) {
        printf("第 %d 位：%.1f（%s）\n", i + 1, scores[i], grade_text(scores[i]));
    }
    return 0;
}''',
                },
            ],
        },
    ],
    "errors_extra": [
        {
            "msg": "fatal error: scores.h: No such file or directory",
            "cause": "头文件不在当前源文件目录也未通过 -I 指定搜索路径，或文件名大小写不一致。",
            "fix": "把 .h 与 .c 放在同一目录，或使用 -Iinclude 指定目录；Windows 下确认大小写与磁盘一致。",
        },
        {
            "msg": "multiple definition of `calc_avg'",
            "cause": "把函数实现写进了被多个 .c 包含的头文件，或编译时重复传入了同一个 .c 文件。",
            "fix": "头文件只留函数原型，实现移入 .c；检查 gcc 命令是否重复列出源文件。",
        },
        {
            "msg": "warning: suggest parentheses around arithmetic in operand of '^' / 宏展开结果异常",
            "cause": "函数宏未给参数和整体表达式加括号，导致优先级错误，或宏参数有自增副作用。",
            "fix": "每个参数与整体都加括号；含副作用的表达式不要作为宏参数，改用 static inline 函数。",
        },
        {
            "msg": "undefined reference to `calc_avg' 且头文件和实现看起来都在",
            "cause": "编译命令只写了 main.c，漏掉了 scores.c；或 scores.c 中函数名拼写与原型不一致。",
            "fix": "执行 gcc -std=c11 -Wall main.c scores.c -o app.exe，把全部实现文件一并编译链接。",
        },
    ],
    "exercises": {
        "concept": [
            "#include <stdio.h> 与 #include \"scores.h\" 的查找顺序有何不同？",
            "为什么头文件需要 #ifndef 保护？没有保护时可能报什么错？",
            "#define SQUARE(x) x*x 与 #define SQUARE(x) ((x)*(x)) 在 SQUARE(1+2) 上结果有何差异？",
            "extern int g; 与 int g; 的区别是什么？全局变量定义能出现几次？",
        ],
        "read": [
            "阅读 #define MAX(a,b) ((a)>(b)?(a):(b))，求 MAX(2, 3) 与 MAX(1+2, 4) 的值。",
            "int i = 1; 执行 int x = SQUARE(i++);（SQUARE 定义为 ((x)*(x))）后，x 与 i 各是多少？说明宏副作用。",
            "gcc -std=c11 -DDEBUG main.c 与 gcc -std=c11 main.c 编译出的程序在 #ifdef DEBUG 部分有何差别？",
        ],
        "code": [
            {
                "q": "编写头文件 mymath.h（含保护）与源文件 mymath.c，实现 int add(int a,int b) 与 int square(int x)，再写一个 main.c 调用它们并编译运行。",
                "hint": "头文件只放原型，源文件放定义；编译命令需包含两个 .c。",
                "ref": {
                    "cap": "参考代码　mymath.h + mymath.c + main.c（三个文件）",
                    "src": r'''/* ===== mymath.h ===== */
#ifndef MYMATH_H
#define MYMATH_H
int add(int a, int b);
int square(int x);
#endif

/* ===== mymath.c ===== */
#include "mymath.h"
int add(int a, int b) { return a + b; }
int square(int x) { return x * x; }

/* ===== main.c ===== */
#include <stdio.h>
#include "mymath.h"
int main(void) {
    printf("3+4=%d, 5^2=%d\n", add(3, 4), square(5));
    return 0;
}
/* 编译：gcc -std=c11 -Wall main.c mymath.c -o app.exe */''',
                },
            },
        ],
    },
    "ai_extra": [
        "问工程：帮我设计这个 200 行程序的 .h / .c 拆分方案，说明每个文件的职责，先不要写代码。",
        "问报错：我编译时提示 multiple definition，帮我判断是不是头文件里写了函数实现。",
        "问宏：解释为什么 #define LOG do{...}while(0) 比直接写花括号更安全。",
        "问编译：-DDEBUG 在编译的哪个阶段起作用？为什么发布版不会出现调试打印？",
    ],
    "summary_points": [
        "预处理在编译前做文本替换：#include 粘贴文件、#define 替换宏、#ifdef/#if 决定参与编译的代码。",
        "头文件放声明与类型，源文件放定义；用 #ifndef 保护避免重复包含，用 extern 声明跨文件全局变量。",
        "宏没有类型检查且参数可能被多次求值，常量优先 const/enum，小逻辑优先 static inline。",
        "多文件工程编译须列出所有 .c 文件，并用 -I 指定头文件目录、用 -DDEBUG 控制调试输出。",
    ],
    "next": "第 9 章进入 C 语言核心难点：地址、指针、动态内存与常见内存错误。",
}

EXPAND[9] = {
    "goals_extra": {
        "知识": ["从内存视角解释 &、* 与指针类型的关系", "区分栈与堆、野指针与空指针、内存泄漏与越界访问"],
        "能力": ["用指针参数实现真正的两数交换与多结果输出", "用 malloc/realloc/free 构建可增长的动态成绩表并正确释放"],
        "素养": ["每次动态分配后检查返回值，每次 free 后及时置 NULL", "用 Valgrind/AddressSanitizer 或逐行追踪验证内存安全"],
    },
    "map_extra": [
        ("第四组 · 指针基础", ["& 取地址 / * 解引用", "指针类型决定步长", "空指针 NULL", "野指针与未初始化"]),
        ("第五组 · 指针与数组", ["数组名即首地址", "p[i] ≡ *(p+i)", "指针加减运算", "数组名不可 ++"]),
        ("第六组 · 指针参数", ["传地址修改实参", "const int *p", "int *const p", "输出参数"]),
        ("第七组 · 动态内存", ["栈 vs 堆", "malloc / calloc", "realloc / free", "内存泄漏与重复释放"]),
    ],
    "sections": [
        {
            "h": "9.4 地址与指针变量：三个视角讲透指针",
            "p": [
                "内存视角：每个字节都有唯一编号（地址），变量占据若干连续字节，首字节编号就是变量地址。&x 取得 x 的地址，*p 按 p 中保存的地址去访问那个内存单元，称为解引用。指针变量本身也是变量，它存的不是普通数值，而是「另一个对象的地址」。",
                "类型视角：int *p 与 double *q 保存的都是地址，但类型决定了两件事——解引用时按几个字节解释（int 通常 4 字节、double 通常 8 字节），以及 p+1 跳过几个字节（步长分别为 sizeof(int)、sizeof(double)）。这就是「指针类型是地址的使用说明书」。",
                "操作视角：int x = 10; int *p = &x; 之后 *p 与 x 指向同一块内存，执行 *p = 20 会直接把 x 改为 20。声明指针时若暂时不指向有效对象，必须初始化为 NULL（#include <stddef.h> 或 stdio.h），绝不能留未初始化的野指针。",
            ],
            "codes": [
                {
                    "cap": "例 9-4　pointer_basic.c：取地址、解引用与指针类型步长",
                    "src": r'''#include <stdio.h>

int main(void) {
    int x = 10;
    int *p = &x;          /* p 保存 x 的地址 */
    double d = 3.5;
    double *q = &d;

    printf("x=%d, &x=%p, p=%p, *p=%d\n", x, (void *)&x, (void *)p, *p);
    *p = 20;              /* 通过指针修改 x */
    printf("执行 *p=20 后，x=%d\n", x);
    printf("p+1 比 p 多 %zu 字节，q+1 比 q 多 %zu 字节\n",
           (size_t)((char *)(p + 1) - (char *)p),
           (size_t)((char *)(q + 1) - (char *)q));
    printf("空指针：%p\n", (void *)NULL);
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "野指针比空指针更危险",
                "items": [
                    "空指针 NULL 明确表示「不指向任何对象」，解引用它会立即崩溃，容易定位。",
                    "野指针保存的是一个无效或已释放的地址，解引用可能悄悄改坏别的内存，也可能随机崩溃，危害更大。",
                    "杜绝野指针三原则：声明即初始化（NULL 或有效地址）；free 后立即置 NULL；不返回局部变量地址。",
                ],
            },
        },
        {
            "h": "9.5 指针与数组：数组名就是首元素地址",
            "p": [
                "数组名在绝大多数表达式中会自动转换为「指向第 0 个元素的指针」。若 int a[5] = {10,20,30,40,50}; int *p = a; 则 p 指向 a[0]，p + i 指向 a[i]，于是 p[i] 与 *(p + i) 完全等价，a[i] 与 *(a + i) 也完全等价。",
                "但数组名与指针变量并非完全相同：数组名是地址常量，不能写 a++ 或 a = p；而指针是变量，可以 p++ 遍历数组。另外 sizeof(a) 得到整个数组字节数，sizeof(p) 只得到指针本身大小（64 位系统通常 8 字节）。数组作为函数参数后会退化为指针，函数内 sizeof 因此拿不到原数组长度，必须额外传长度参数。",
                "用指针遍历数组时，务必清楚边界：允许指向「末尾元素之后一个位置」（如 p + 5 合法，可用于循环结束比较），但不允许解引用它，更不能越界读写。",
            ],
            "codes": [
                {
                    "cap": "例 9-5　ptr_array.c：下标法、指针法与 sizeof 差异",
                    "src": r'''#include <stdio.h>

int main(void) {
    int a[5] = {10, 20, 30, 40, 50};
    int *p = a;

    printf("a[2]=%d, *(a+2)=%d, p[2]=%d, *(p+2)=%d\n",
           a[2], *(a + 2), p[2], *(p + 2));
    printf("sizeof(a)=%zu, sizeof(p)=%zu\n", sizeof(a), sizeof(p));
    for (int *q = a; q < a + 5; q++) {
        printf("%d ", *q);
    }
    printf("\n");
    /* a++ 非法（数组名是常量）；p++ 合法 */
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "key",
                "title": "指针运算三条规定",
                "items": [
                    "p + n 的地址增量是 n × sizeof(*p)，不是 n 字节。",
                    "两个同类型指针相减 p2 - p1 得到相隔的元素个数（ptrdiff_t），常用于求数组元素个数。",
                    "只能在同一数组范围内做指针加减与比较；不同数组的指针相减或比较是未定义行为。",
                ],
            },
        },
        {
            "h": "9.6 指针作函数参数：真正修改外部变量",
            "p": [
                "第 7 章的 swap 失败，是因为普通变量传的是副本。改为 void swap(int *pa, int *pb)，调用时传 &x、&y，函数内通过 *pa 与 *pb 交换的是调用者栈帧里的真实变量，因此交换生效。记住口诀：「要改谁，就传谁的地址」。",
                "const 与指针结合有两种常见位置，含义截然不同：const int *p（或 int const *p）表示「不能通过 p 修改所指数据」，常用于只读遍历数组；int *const p 表示「p 本身不能再指向别处」，但所指数据可改。读声明时从右往左念最不容易混。",
                "指针还让函数能「返回」多个结果：把需要写回的变量地址作为参数传入，函数内用 *out = 值; 写回。第 12 章的综合项目会大量使用输出参数与结构体返回值。",
            ],
            "codes": [
                {
                    "cap": "例 9-6　ptr_param.c：真正交换 + 多结果输出 + const 只读保护",
                    "src": r'''#include <stdio.h>

void swap(int *pa, int *pb) {
    int t = *pa;
    *pa = *pb;
    *pb = t;
}
void min_max(const int a[], int n, int *out_min, int *out_max) {
    *out_min = *out_max = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] < *out_min) *out_min = a[i];
        if (a[i] > *out_max) *out_max = a[i];
    }
}

int main(void) {
    int x = 3, y = 8;
    swap(&x, &y);
    printf("交换后：x=%d, y=%d\n", x, y);

    int a[4] = {88, 92, 76, 85}, lo, hi;
    min_max(a, 4, &lo, &hi);
    printf("最低 %d，最高 %d\n", lo, hi);
    return 0;
}''',
                },
            ],
        },
        {
            "h": "9.7 动态内存：栈与堆、malloc/calloc/realloc/free",
            "p": [
                "此前数组大小都在编译期固定，而实际业务中「录入人数」往往运行时才知道。栈（stack）由编译器自动分配释放、容量较小、函数返回即失效；堆（heap）由程序员通过标准库手动申请释放、容量大得多、生命周期由自己控制。动态内存就在堆上。",
                "malloc(size) 申请 size 字节的原始内存并返回 void *，内容未初始化；calloc(n, size) 申请 n 个 size 字节并全部清零；realloc(ptr, new_size) 调整已分配区域大小，可能移动内存并返回新地址；free(ptr) 归还内存。四者声明在 stdlib.h。",
                "malloc 必须检查返回值是否为 NULL（内存不足时申请失败），使用 sizeof(*p) 计算元素大小以避免类型写错。free 之后原指针变成悬空指针，应立即置 NULL；对同一块内存 free 两次、或 free 非 malloc 返回的地址，都是未定义行为。",
            ],
            "table": {
                "cap": "表 9-1　动态内存四函数对照",
                "head": ["函数", "作用", "关键点"],
                "rows": [
                    ["malloc(n)", "申请 n 字节，不初始化", "必须检查 != NULL；内容为不确定值"],
                    ["calloc(n, s)", "申请 n×s 字节并清零", "适合计数、标志数组"],
                    ["realloc(p, n)", "调整为 n 字节", "可能返回新地址，需用临时指针接收"],
                    ["free(p)", "释放 p 指向的堆块", "只释放一次；之后把 p 置 NULL"],
                ],
            },
            "codes": [
                {
                    "cap": "例 9-7　dynamic_basic.c：动态申请、写入、扩容与释放",
                    "src": r'''#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n = 4, i;
    int *a = (int *)malloc(n * sizeof(*a));
    if (a == NULL) {
        printf("内存分配失败。\n");
        return 1;
    }
    for (i = 0; i < n; i++) a[i] = (i + 1) * 10;

    /* 扩容到 6 个元素：先用临时指针接收，防止 realloc 失败丢失原地址 */
    int *tmp = (int *)realloc(a, 6 * sizeof(*a));
    if (tmp == NULL) {
        free(a);
        printf("扩容失败，已释放原内存。\n");
        return 1;
    }
    a = tmp;
    a[4] = 50; a[5] = 60;
    for (i = 0; i < 6; i++) printf("%d ", a[i]);
    printf("\n");

    free(a);
    a = NULL;                 /* 防止悬空指针 */
    return 0;
}''',
                },
            ],
            "tip": {
                "type": "warn",
                "title": "动态内存四大事故",
                "items": [
                    "内存泄漏：malloc 后忘记 free，程序长时间运行会耗尽内存。",
                    "丢失首地址：对 p++ 后再 free(p)，释放的不是起始地址；应另存备份指针。",
                    "重复释放：对同一地址 free 两次，会破坏堆管理结构。",
                    "越界访问：申请 4 个 int 却写到 a[4]，可能破坏堆元数据导致崩溃。",
                ],
            },
        },
        {
            "h": "9.8 动态数组实战：可增长的成绩表",
            "p": [
                "把动态内存与循环结合，就能实现「人数运行时输入」的成绩表：先读入 n，用 malloc 申请 n 个 double，逐个录入与统计，最后 free。相比固定 MAX_MEMBERS 的数组，它既不会浪费空间，也不会因人数超限而截断。",
                "若需要在运行中追加成员，可封装「容量 capacity + 已用长度 count」两个量：当 count == capacity 时用 realloc 把容量翻倍，再写入新元素。这是动态数组（vector）的基本原理，后续 Java/Python 的列表扩容也是同一思想。",
                "每次写动态代码都按「申请 → 判空 → 使用（不越界）→ 释放 → 置 NULL」五步核对，能挡住绝大多数内存错误。",
            ],
            "codes": [
                {
                    "cap": "例 9-8　dynamic_scores.c：运行时确定人数的动态成绩表（C11）",
                    "src": r'''#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n, pass = 0;
    double *scores, sum = 0.0;

    printf("成员人数：");
    if (scanf("%d", &n) != 1 || n <= 0) return 1;

    scores = (double *)malloc((size_t)n * sizeof(*scores));
    if (scores == NULL) {
        printf("内存不足，分配失败。\n");
        return 1;
    }
    for (int i = 0; i < n; i++) {
        printf("第 %d 位成绩(0-100)：", i + 1);
        if (scanf("%lf", &scores[i]) != 1 ||
            scores[i] < 0 || scores[i] > 100) {
            free(scores);
            scores = NULL;
            printf("输入无效，已终止。\n");
            return 1;
        }
        sum += scores[i];
        if (scores[i] >= 60.0) pass++;
    }
    printf("平均 %.2f，及格 %d/%d 人，及格率 %.1f%%\n",
           sum / n, pass, n, (double)pass / n * 100.0);
    free(scores);
    scores = NULL;
    return 0;
}''',
                },
            ],
            "faq": [
                ("malloc(0) 会返回 NULL 吗？", "C 标准允许返回 NULL，也允许返回一个可供 free 的唯一非空指针，行为实现相关。不要依赖 malloc(0)，需要 0 个元素时直接不分配。"),
                ("free 之后内存里的数据还在吗？", "free 只是把这块内存归还给分配器，内容可能暂时未被擦除，但它已不属于你的程序，再读取就是未定义行为（use-after-free）。free 后立刻置 NULL 是最有效的防护。"),
                ("为什么 malloc 前要写 (int *) 强转？", "在 C 语言中 void * 可以隐式转换为任意对象指针，不需要强转；加上强转反而能掩盖「忘记 #include <stdlib.h>」的错误。课程写法保留强转便于初学识别类型，但需确保已包含 stdlib.h。"),
            ],
        },
        {
            "h": "9.9 进阶速览：多级指针与函数指针（了解）",
            "p": [
                "指针本身也是变量，也有地址，因此可以有「指向指针的指针」：int **pp = &p;，此时 *pp 等价于 p，**pp 等价于 x。它常用于「函数需要修改调用者手里的指针变量本身」，例如安全封装 realloc：void grow(int **p, int new_n) { *p = realloc(*p, ...); }。",
                "函数指针保存的是函数入口地址，声明如 int (*fp)(int, int) = add;，之后 fp(3, 4) 与 add(3, 4) 效果相同。它是实现回调机制的基础（标准库 qsort 的比较函数参数就是函数指针），初学阶段只需认识形式，第 12 章实战时再按需深入。",
                "掌握指针的关键不是背符号，而是每写一行都问自己三个问题：这个地址指向哪块内存？这块内存有多大、什么类型？它还有效吗（是否已释放）？养成这个习惯，就能把 C 最难的部分变成最可控的部分。",
            ],
            "codes": [
                {
                    "cap": "例 9-9　func_ptr.c：函数指针与二级指针最小示例",
                    "src": r'''#include <stdio.h>

int add(int a, int b) { return a + b; }
int sub(int a, int b) { return a - b; }

int main(void) {
    int (*op)(int, int) = add;      /* 函数指针指向 add */
    printf("add(7,3)=%d\n", op(7, 3));
    op = sub;
    printf("sub(7,3)=%d\n", op(7, 3));

    int x = 42;
    int *p = &x;
    int **pp = &p;
    printf("**pp=%d\n", **pp);
    return 0;
}''',
                },
            ],
        },
    ],
    "errors_extra": [
        {
            "msg": "warning: assignment to 'int *' from 'int' makes pointer from integer without a cast",
            "cause": "把数值直接赋给指针，或声明指针时漏写星号（如 int p; p = &x;）。",
            "fix": "声明写 int *p = &x;；指针只能接收地址或 NULL，不能接收普通整数。",
        },
        {
            "msg": "Segmentation fault / 程序停止工作（访问非法地址）",
            "cause": "解引用未初始化指针、空指针、已 free 的指针或越界地址。",
            "fix": "声明即初始化为 NULL；解引用前确认非 NULL；free 后立刻置 NULL；核对下标范围。",
        },
        {
            "msg": "free(): double free detected in tcache 2 / invalid pointer",
            "cause": "重复释放同一地址，或释放的不是 malloc/calloc/realloc 返回的首地址。",
            "fix": "每块内存只 free 一次，free 后立即置 NULL；不要对 p++ 后的指针调用 free。",
        },
        {
            "msg": "realloc 后原数据丢失或程序崩溃",
            "cause": "写成 a = realloc(a, new_size);，当 realloc 失败返回 NULL 时原地址被覆盖，造成内存泄漏且后续解引用 NULL。",
            "fix": "先用临时指针接收：int *tmp = realloc(a, new_size); if (tmp != NULL) a = tmp; else { free(a); ... }。",
        },
    ],
    "exercises": {
        "concept": [
            "int *p; 与 *p = 5; 分别有什么问题？为什么必须先让 p 指向有效内存？",
            "int *p 与 double *q 都保存地址，它们的 p+1 步长为什么不同？",
            "const int *p 与 int *const p 的含义有何区别？",
            "malloc、calloc、realloc、free 各做什么？为什么 realloc 不能直接用原指针接收返回值？",
        ],
        "read": [
            "int a[3] = {1,2,3}; int *p = a; 求 *(p+2)、p[1]、*p++ 的值（先说明 *p++ 的运算顺序）。",
            "int x=10, y=20; int *p=&x, *q=&y; *p=*q; 执行后 x 与 y 分别是多少？",
            "下列代码错在哪里：int *p = malloc(sizeof(int)); p = 100; free(p);",
        ],
        "code": [
            {
                "q": "编写程序 swap_ptr.c：用指针参数实现两个 double 的交换，在 main 中读入两个数，输出交换前后的值。",
                "hint": "void swap(double *a, double *b)，调用 swap(&x, &y)。",
                "ref": {
                    "cap": "参考代码　swap_ptr.c（C11）",
                    "src": r'''#include <stdio.h>

void swap(double *a, double *b) {
    double t = *a;
    *a = *b;
    *b = t;
}

int main(void) {
    double x, y;
    printf("输入两个数：");
    if (scanf("%lf %lf", &x, &y) != 2) return 1;
    printf("交换前：%.2f, %.2f\n", x, y);
    swap(&x, &y);
    printf("交换后：%.2f, %.2f\n", x, y);
    return 0;
}''',
                },
            },
            {
                "q": "编写程序 dyn_max.c：运行时输入 n（1～100），动态分配 n 个 int，读入后求最大值并释放内存；分配失败或输入非法时安全退出。",
                "hint": "int *a = malloc(n * sizeof(*a)); 检查 NULL；用 a[0] 初始化 max；结束 free(a); a = NULL;。",
                "ref": {
                    "cap": "参考代码　dyn_max.c（C11）",
                    "src": r'''#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n, max;
    printf("元素个数(1-100)：");
    if (scanf("%d", &n) != 1 || n < 1 || n > 100) return 1;

    int *a = (int *)malloc((size_t)n * sizeof(*a));
    if (a == NULL) {
        printf("内存分配失败。\n");
        return 1;
    }
    for (int i = 0; i < n; i++) {
        if (scanf("%d", &a[i]) != 1) {
            free(a);
            return 1;
        }
        if (i == 0 || a[i] > max) max = a[i];
    }
    printf("最大值：%d\n", max);
    free(a);
    a = NULL;
    return 0;
}''',
                },
            },
        ],
    },
    "ai_extra": [
        "问内存：用「内存视角-类型视角-操作视角」解释 int **pp = &p;，并画文字示意图。",
        "问排错：我的程序偶发 Segmentation fault，帮我按野指针、空指针、越界、重复释放四类排查。",
        "问审查：检查这段 malloc/realloc/free 代码是否有内存泄漏或 realloc 失败丢地址的风险。",
        "问辨析：const int *p、int const *p、int *const p 三者分别限制什么？",
    ],
    "summary_points": [
        "指针保存地址，其类型决定解引用的字节数与加减步长；声明即初始化，解引用前确保有效。",
        "数组名是首元素地址常量，p[i] 等价于 *(p+i)；数组作参数退化为指针，须另传长度。",
        "要修改外部普通变量必须传其地址；const 修饰目标与修饰指针变量含义不同。",
        "堆内存用 malloc/calloc/realloc/free 管理，遵循「申请→判空→不越界→释放→置 NULL」五步。",
    ],
    "next": "第 10 章把多个字段打包为一个整体：结构体、共用体、枚举与 typedef。",
}
