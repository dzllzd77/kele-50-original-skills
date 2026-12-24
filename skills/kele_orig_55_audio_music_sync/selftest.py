# -*- coding: utf-8 -*-
"""无密钥自测：校验 SKILL.md 章节与红线，并跑小逻辑断言。"""
import pathlib
here = pathlib.Path(__file__).parent
text = (here / "SKILL.md").read_text(encoding="utf-8")
for sec in ["## 用途", "## 输入", "## 步骤", "## 输出", "## 红线"]:
    assert sec in text, f"缺少章节 {sec}"
for kw in ["AI 生成声明", "片尾", "阿乐", "静态", "真动态", "不搬运", "不刷量"]:
    assert kw in text, f"红线缺少 {kw}"
for bad in ["sk-", "api_key", "password="]:
    assert bad not in text.lower(), "不应含密钥字样"

def ducking_ok(voice_db, music_db):
    """人声出现时配乐应比人声低6-10dB以上才不抢话。"""
    return voice_db - music_db >= 6

def card_points_ok(n):
    return 1 <= n <= 5

assert ducking_ok(-6, -14)
assert not ducking_ok(-6, -8)
assert card_points_ok(3)
assert not card_points_ok(9)
print("PASS kele_orig_55_audio_music_sync")
