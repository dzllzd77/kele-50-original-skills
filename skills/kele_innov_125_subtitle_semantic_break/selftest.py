#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：字幕语义断句"""
import pathlib
def break_ok(line):
    return 4<=len(line)<=18
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","语义断句","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert break_ok('不会编程也能接单')
    print("PASS kele_innov_125_subtitle_semantic_break")
if __name__=="__main__":
    main()
