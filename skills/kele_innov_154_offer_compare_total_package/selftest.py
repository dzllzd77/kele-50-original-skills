#!/usr/bin/env python3
"""零依赖自测：Offer总包对比"""
import pathlib
def score(o):
    return sum(o.get(k,0) for k in ['月薪','社保','双休','通勤','成长'])
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['月薪', '社保', '双休', '通勤', '成长']:
        assert kw in text, kw
    assert "总包对比" in text
    assert score({'月薪':3,'社保':2,'双休':2,'通勤':1,'成长':2})==10
    print("PASS kele_innov_154_offer_compare_total_package")
if __name__=="__main__":
    main()
