#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：产品演示镜头设计"""
import pathlib
def demo_ok(seq):
    return seq==['before','action','after']
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","产品演示","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert demo_ok(['before','action','after'])
    print("PASS kele_innov_135_product_demo_shot")
if __name__=="__main__":
    main()
