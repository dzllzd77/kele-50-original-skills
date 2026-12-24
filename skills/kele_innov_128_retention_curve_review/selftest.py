#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：留存曲线复盘"""
import pathlib
def drop_point(curve):
    drops=[curve[i]-curve[i+1] for i in range(len(curve)-1)]
    return drops.index(max(drops))
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","留存曲线","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert drop_point([1.0,0.9,0.5,0.45])==1
    print("PASS kele_innov_128_retention_curve_review")
if __name__=="__main__":
    main()
