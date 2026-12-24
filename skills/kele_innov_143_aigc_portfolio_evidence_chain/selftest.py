#!/usr/bin/env python3
"""零依赖自测：AIGC作品集证据链"""
import pathlib
def check_chain(items):
    return set(['提示词','分镜','迭代','成片']).issubset(set(items))
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['提示词', '分镜', '迭代', '成片']:
        assert kw in text, kw
    assert "证据链" in text
    assert check_chain(['提示词','分镜','迭代','成片']) and not check_chain(['成片'])
    print("PASS kele_innov_143_aigc_portfolio_evidence_chain")
if __name__=="__main__":
    main()
