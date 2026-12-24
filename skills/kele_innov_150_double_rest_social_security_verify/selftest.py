#!/usr/bin/env python3
"""零依赖自测：双休社保核验"""
import pathlib
def check_verify(answers):
    return all(answers.get(k) for k in ['双休','社保','试用期'])
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['双休', '社保', '试用期']:
        assert kw in text, kw
    assert "双休社保核验" in text
    assert check_verify({'双休':'是','社保':'入职缴','试用期':'3月'}) and not check_verify({'双休':'是'})
    print("PASS kele_innov_150_double_rest_social_security_verify")
if __name__=="__main__":
    main()
