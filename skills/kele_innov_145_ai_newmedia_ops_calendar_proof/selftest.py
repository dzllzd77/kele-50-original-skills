#!/usr/bin/env python3
"""零依赖自测：AI新媒体运营排期证明"""
import pathlib
def check_calendar(rows):
    return bool(rows) and all(all(k in r for k in ['选题日历','发布时间','复盘']) for r in rows)
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['选题日历', '发布时间', '复盘']:
        assert kw in text, kw
    assert "排期证明" in text
    assert check_calendar([{'选题日历':'周一','发布时间':'19:00','复盘':'已做'}]) and not check_calendar([])
    print("PASS kele_innov_145_ai_newmedia_ops_calendar_proof")
if __name__=="__main__":
    main()
