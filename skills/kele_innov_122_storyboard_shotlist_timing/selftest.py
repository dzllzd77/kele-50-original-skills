#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：分镜时长配比表"""
import pathlib
def total_seconds(shots):
    return sum(shots)
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","分镜时长","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert total_seconds([3,5,7])==15
    print("PASS kele_innov_122_storyboard_shotlist_timing")
if __name__=="__main__":
    main()
