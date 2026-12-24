#!/usr/bin/env python3
"""零依赖自测：投递批次节奏防限流"""
import pathlib
def check_batch(sent,limit):
    return sent<limit
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['分批', '上限', '频繁提示']:
        assert kw in text, kw
    assert "批次节奏" in text
    assert check_batch(40,50) and not check_batch(50,50)
    print("PASS kele_innov_157_application_batch_rhythm")
if __name__=="__main__":
    main()
