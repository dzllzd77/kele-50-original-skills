#!/usr/bin/env python3
"""零依赖自测：AI产品运营简历切角"""
import pathlib
def check_angle(text):
    return all(k in text for k in ['用户问题','功能取舍','上线反馈'])
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['用户问题', '功能取舍', '上线反馈']:
        assert kw in text, kw
    assert "产品运营切角" in text
    assert check_angle('用户问题 功能取舍 上线反馈')==True and check_angle('只写工具名')==False
    print("PASS kele_innov_141_ai_product_ops_resume_angle")
if __name__=="__main__":
    main()
