#!/usr/bin/env python3
"""零依赖自测：招聘官首回30秒"""
import pathlib
def check_reply(text):
    return all(k in text for k in ['匹配点','可聊时间','附件']) and len(text)<=220
def main():
    text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
    for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
        assert sec in text, sec
    for kw in ['匹配点', '可聊时间', '附件']:
        assert kw in text, kw
    assert "首回30秒" in text
    assert check_reply('匹配点:AIGC 可聊时间:今天 附件:简历') and not check_reply('您好')
    print("PASS kele_innov_151_recruiter_first_reply_30s")
if __name__=="__main__":
    main()
