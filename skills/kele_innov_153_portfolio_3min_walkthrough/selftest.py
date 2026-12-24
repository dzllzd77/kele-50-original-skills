#!/usr/bin/env python3
"""零依赖自测：作品集3分钟讲解"""
import pathlib
def check_time(parts):
    return sum(parts)==180
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['30秒', '90秒', '60秒']:
        assert kw in text, kw
    assert "3分钟讲解" in text
    assert check_time([30,90,60]) and not check_time([30,90])
    print("PASS kele_innov_153_portfolio_3min_walkthrough")
if __name__=="__main__":
    main()
