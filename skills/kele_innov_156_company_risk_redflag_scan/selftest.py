#!/usr/bin/env python3
"""零依赖自测：公司风险红旗扫描"""
import pathlib
def scan(text):
    flags=['保证金','收费培训','刷单']
    return [f for f in flags if f in text]
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['保证金', '收费培训', '合同主体']:
        assert kw in text, kw
    assert "红旗扫描" in text
    assert scan('需交保证金')==['保证金'] and scan('正常岗位')==[]
    print("PASS kele_innov_156_company_risk_redflag_scan")
if __name__=="__main__":
    main()
