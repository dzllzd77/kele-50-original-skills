#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：受众画像选题角度"""
import pathlib
def angle_ok(persona,pain):
    return bool(persona and pain)
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","受众画像","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert angle_ok('本地商家','没流量')
    print("PASS kele_innov_138_audience_persona_angle")
if __name__=="__main__":
    main()
