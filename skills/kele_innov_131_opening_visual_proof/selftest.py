#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：开场视觉证据"""
import pathlib
def proof_first(shots):
    return shots[0]=='result'
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","视觉证据","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert proof_first(['result','process'])
    print("PASS kele_innov_131_opening_visual_proof")
if __name__=="__main__":
    main()
