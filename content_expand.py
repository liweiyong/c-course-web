# -*- coding: utf-8 -*-
"""《C程序设计》12 章扩充教材数据汇总（零基础分层精讲）。

由 4 个分章模块合并而成，books 目录由 tools_build_site.py 与 content_data.py 一起渲染：
  - expand_ch01_03.py  第 1–3 章：环境与构建链、数据类型与运算、输入输出
  - expand_ch04_06.py  第 4–6 章：选择结构、循环结构、数组与字符串
  - expand_ch07_09.py  第 7–9 章：函数与模块化、预处理与工程组织、指针与动态内存
  - expand_ch10_12.py  第 10–12 章：结构体与枚举、文件与调试、综合实战
保持 8 段式体例、12 章 72 学时 26 个实训任务的课程口径不变。
"""
from expand_ch01_03 import EXPAND as E1
from expand_ch04_06 import EXPAND as E2
from expand_ch07_09 import EXPAND as E3
from expand_ch10_12 import EXPAND as E4

EXPAND = {}
for _part in (E1, E2, E3, E4):
    EXPAND.update(_part)
