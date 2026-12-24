#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：循环结尾设计"""
import pathlib
def loop_ok(first,last):
    return first in last or last in first
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","循环结尾","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert loop_ok('不会编程','所以不会编程也能开始')
    print("PASS kele_innov_140_loop_ending_design")
if __name__=="__main__":
    main()
