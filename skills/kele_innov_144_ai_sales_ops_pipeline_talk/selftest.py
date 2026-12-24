#!/usr/bin/env python3
"""零依赖自测：AI销售运营管道话术"""
import pathlib
def check_pipeline(stages):
    return stages==['线索','跟进','转化']
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['线索', '跟进', '转化']:
        assert kw in text, kw
    assert "销售管道" in text
    assert check_pipeline(['线索','跟进','转化']) and not check_pipeline(['转化','线索'])
    print("PASS kele_innov_144_ai_sales_ops_pipeline_talk")
if __name__=="__main__":
    main()
