#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：选题系列化规划"""
import pathlib
def series_count(weeks,per_week):
    return weeks*per_week
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","系列选题","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert series_count(4,3)==12
    print("PASS kele_innov_127_topic_series_planning")
if __name__=="__main__":
    main()
