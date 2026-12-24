#!/usr/bin/env python3
"""零依赖自测：六方向面试题库"""
import pathlib
def check_bank(bank):
    return len(bank)==6 and all(v for v in bank.values())
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['六方向', '高频题', '答题要点']:
        assert kw in text, kw
    assert "面试题库" in text
    assert check_bank({str(i):['q'] for i in range(6)}) and not check_bank({'a':['q']})
    print("PASS kele_innov_159_interview_question_bank_six")
if __name__=="__main__":
    main()
