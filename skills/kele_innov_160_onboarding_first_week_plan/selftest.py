#!/usr/bin/env python3
"""零依赖自测：入职首周计划"""
import pathlib
def check_week(tasks):
    return set(['熟悉业务','交付小件','建立台账']).issubset(set(tasks))
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['熟悉业务', '交付小件', '建立台账']:
        assert kw in text, kw
    assert "首周计划" in text
    assert check_week(['熟悉业务','交付小件','建立台账']) and not check_week(['熟悉业务'])
    print("PASS kele_innov_160_onboarding_first_week_plan")
if __name__=="__main__":
    main()
