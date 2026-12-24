#!/usr/bin/env python3
"""零依赖自测：上海地点通勤筛选"""
import pathlib
def check_commute(minutes,remote):
    return remote or minutes<=90
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['上海', '通勤', '远程']:
        assert kw in text, kw
    assert "通勤筛选" in text
    assert check_commute(60,False) and not check_commute(150,False) and check_commute(150,True)
    print("PASS kele_innov_149_shanghai_location_commute_filter")
if __name__=="__main__":
    main()
