#!/usr/bin/env python3
"""零依赖自测：薪资谈判锚点"""
import pathlib
def check_anchor(low,high,ask):
    return low<=ask<=high
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['市场区间', '匹配证据', '本人确认']:
        assert kw in text, kw
    assert "谈判锚点" in text
    assert check_anchor(10,15,13) and not check_anchor(10,15,20)
    print("PASS kele_innov_155_salary_negotiation_anchor")
if __name__=="__main__":
    main()
