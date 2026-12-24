#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：双人对话脚本"""
import pathlib
def turns_ok(turns):
    return all(turns[i]!=turns[i+1] for i in range(len(turns)-1))
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","双人对话","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert turns_ok(['A','B','A'])
    print("PASS kele_innov_134_dialogue_duet_script")
if __name__=="__main__":
    main()
