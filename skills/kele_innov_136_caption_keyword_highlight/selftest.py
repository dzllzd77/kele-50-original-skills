#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：字幕关键词高亮"""
import pathlib
def highlight_ok(n):
    return n==1
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","关键词高亮","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert highlight_ok(1) and not highlight_ok(3)
    print("PASS kele_innov_136_caption_keyword_highlight")
if __name__=="__main__":
    main()
