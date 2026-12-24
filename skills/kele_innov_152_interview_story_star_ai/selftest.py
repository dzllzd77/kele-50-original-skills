#!/usr/bin/env python3
"""零依赖自测：面试STAR AI故事"""
import pathlib
def check_star(d):
    return all(d.get(k) for k in ['情境','任务','行动','结果'])
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['情境', '任务', '行动', '结果']:
        assert kw in text, kw
    assert "STAR故事" in text
    assert check_star({'情境':'s','任务':'t','行动':'a','结果':'r'}) and not check_star({'情境':'s'})
    print("PASS kele_innov_152_interview_story_star_ai")
if __name__=="__main__":
    main()
