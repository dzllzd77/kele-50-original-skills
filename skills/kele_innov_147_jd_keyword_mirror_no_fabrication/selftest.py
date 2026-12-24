#!/usr/bin/env python3
"""零依赖自测：JD关键词镜像不编造"""
import pathlib
def check_mirror(matched,missing):
    return bool(matched) and all(m not in matched for m in missing)
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['真做过', '待补', '不硬凑']:
        assert kw in text, kw
    assert "关键词镜像" in text
    assert check_mirror(['运营'],['编程']) and not check_mirror(['编程'],['编程'])
    print("PASS kele_innov_147_jd_keyword_mirror_no_fabrication")
if __name__=="__main__":
    main()
