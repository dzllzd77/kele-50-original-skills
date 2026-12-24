#!/usr/bin/env python3
"""零依赖自测：AI设计创作需求拆解"""
import pathlib
def check_brief(d):
    return all(d.get(k) for k in ['受众','风格','尺寸','交付格式'])
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['受众', '风格', '尺寸', '交付格式']:
        assert kw in text, kw
    assert "设计拆解" in text
    assert check_brief({'受众':'商家','风格':'简洁','尺寸':'9:16','交付格式':'JPG'}) and not check_brief({'受众':'商家'})
    print("PASS kele_innov_146_ai_design_creation_brief")
if __name__=="__main__":
    main()
