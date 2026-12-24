#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：真动态尾帧衔接链"""
import pathlib
def chain_ok(prev_tail,next_head):
    return prev_tail==next_head
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","尾帧衔接","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert chain_ok('f1','f1')
    print("PASS kele_innov_123_true_motion_prompt_chain")
if __name__=="__main__":
    main()
