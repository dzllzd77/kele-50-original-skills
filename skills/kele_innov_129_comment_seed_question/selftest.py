#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：评论区种子问题"""
import pathlib
def is_open(q):
    return q.endswith('？') and len(q)>=8
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","种子问题","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert is_open('你最想让AI替你做什么？')
    print("PASS kele_innov_129_comment_seed_question")
if __name__=="__main__":
    main()
