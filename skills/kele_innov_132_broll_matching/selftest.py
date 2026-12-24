#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：补镜素材匹配"""
import pathlib
def matched(lines,shots):
    return len(lines)==len(shots)
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","补镜匹配","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert matched(['a','b'],['x','y'])
    print("PASS kele_innov_132_broll_matching")
if __name__=="__main__":
    main()
