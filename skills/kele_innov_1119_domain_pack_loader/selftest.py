#!/usr/bin/env python3
"""领域参数包加载 专属自测"""
import json,pathlib
root=pathlib.Path(__file__).resolve().parents[2]/"domains"
packs=sorted(root.glob("*.json"))
assert len(packs)>=40, len(packs)
legal=json.loads((root/"legal_aid.json").read_text(encoding="utf-8"))
assert legal["risk_level"]=="high" and "律师" in legal["human_review"]
rest=json.loads((root/"restaurant.json").read_text(encoding="utf-8"))
assert any("翻台率" in m["name"] and "/" in m["formula"] for m in rest["metrics"])
assert all(m["min_sample"]>=30 for m in rest["metrics"])
print("PASS packs",len(packs))
