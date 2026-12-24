#!/usr/bin/env python3
"""零依赖自测：上海AI六方向分流投递"""
import pathlib
def route(title):
    dirs=['AI产品运营','AI应用运营','AIGC内容创作','AI销售运营','AI新媒体运营','AI设计创作']
    return next((d for d in dirs if d in title),'待人工确认')
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['AI产品运营', 'AI新媒体运营', 'AI设计创作']:
        assert kw in text, kw
    assert "六方向分流" in text
    assert route('AI新媒体运营专员')=='AI新媒体运营' and route('未知岗')=='待人工确认'
    print("PASS kele_innov_148_six_direction_routing")
if __name__=="__main__":
    main()
