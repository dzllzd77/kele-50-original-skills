#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：钩子AB变体实验"""
import pathlib
def pick_winner(a,b):
    return 'A' if a>=b else 'B'
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","钩子AB","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert pick_winner(0.6,0.5)=='A'
    print("PASS kele_innov_121_hook_ab_variant")
if __name__=="__main__":
    main()
