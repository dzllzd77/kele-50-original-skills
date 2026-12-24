#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：直播切片高光定位"""
import pathlib
def clip_len(start,end):
    return end-start
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","直播切片","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert 20<=clip_len(10,55)<=90
    print("PASS kele_innov_130_live_clip_highlight")
if __name__=="__main__":
    main()
