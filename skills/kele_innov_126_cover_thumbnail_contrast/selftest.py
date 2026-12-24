#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零依赖自测：封面小图可读性"""
import pathlib
def readable(font_px,thumb_w):
    return font_px/thumb_w>=0.08
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for s in ["用途","适用输入","执行步骤","输出物","质量门禁/红线","应用点","封面小图","AI声明","15MB"]:
        assert s in text, f"missing {s}"
    assert text.count("\n1.")>=1
    assert readable(40,400)
    print("PASS kele_innov_126_cover_thumbnail_contrast")
if __name__=="__main__":
    main()
