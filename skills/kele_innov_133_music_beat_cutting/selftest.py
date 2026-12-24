#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：音乐卡点剪辑"""
import pathlib
def on_beat(cut,beats):
    return any(abs(cut-b)<0.08 for b in beats)
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","音乐卡点","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert on_beat(2.02,[1.0,2.0,3.0])
    print("PASS kele_innov_133_music_beat_cutting")
if __name__=="__main__":
    main()
