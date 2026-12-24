#!/usr/bin/env python3
"""零依赖自测：回复跟进阶梯"""
import pathlib
def next_step(days):
    return '1天' if days<3 else '3天' if days<7 else '7天'
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['1天', '3天', '7天', '新信息']:
        assert kw in text, kw
    assert "跟进阶梯" in text
    assert next_step(1)=='1天' and next_step(5)=='3天' and next_step(9)=='7天'
    print("PASS kele_innov_158_reply_sla_followup_ladder")
if __name__=="__main__":
    main()
