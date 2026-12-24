#!/usr/bin/env python3
"""零依赖自测：AI应用运营案例叙事"""
import pathlib
def check_story(parts):
    return list(parts)==['场景','流程','结果']
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['场景', '流程', '结果']:
        assert kw in text, kw
    assert "应用运营案例" in text
    assert check_story(['场景','流程','结果']) and not check_story(['结果','场景'])
    print("PASS kele_innov_142_ai_app_ops_case_story")
if __name__=="__main__":
    main()
