#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：发布时间窗口测试"""
import pathlib
def window_label(hour):
    return '晚高峰' if 19<=hour<=21 else '其他'
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","发布时间","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert window_label(20)=='晚高峰'
    print("PASS kele_innov_137_publish_window_test")
if __name__=="__main__":
    main()
