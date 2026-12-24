#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：配音语速气口校准"""
import pathlib
def est_seconds(chars,cps=4.5):
    return round(chars/cps,1)
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","配音语速","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert est_seconds(45)==10.0
    print("PASS kele_innov_124_voiceover_pacing_breath")
if __name__=="__main__":
    main()
