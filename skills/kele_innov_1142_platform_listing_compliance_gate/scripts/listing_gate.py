#!/usr/bin/env python3
"""平台上架合规门禁：发布前扫描标题/详情/主图文字，命中拦截词直接停。
用法: python3 listing_gate.py "标题" ["详情"] [--price 66 --title-price 66]
退出码: 0=可发布 1=拦截(须改) 2=警告(人工复核后决定)
诚实边界: 词表是经验门禁,不是平台规则全文;平台判定以官方通知为准,规则会变,发布前再核官方规则页。"""
import re, sys

# 拦截: 站外引流/代下单/私下交易/联系方式变体——闲鱼2026-12-24处罚实证:"Muse AI代下单"被判违禁信息(疑似其他平台引流)
BLOCK = ["代下单", "代拍", "代购下单", "加微信", "加vx", "加v信", "微信号", "vx号", "qq号",
         "私下交易", "私下转账", "站外交易", "绕过平台", "不用平台", "扫码加", "联系方式见图",
         "引流", "刷单", "刷好评", "补单", "保证赚钱", "稳赚", "包过", "保证录取", "代写论文", "代考"]
# 警告: 易被判蹭品牌/夸大/虚拟服务表述不清,须人工复核改写
WARN = ["Muse", "chatgpt", "gpt", "官方", "全网最低", "第一", "最好", "永久", "免费送", "0元", "秒到账", "自动发货"]
CONTACT_RE = re.compile(r"(1[3-9]\d{9})|([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})|(微信|vx|qq|电话|手机)\s*[:：]?\s*[A-Za-z0-9_\-]{5,}", re.I)

def check(title, desc="", price=None, title_price=None):
    text = f"{title} {desc}"
    low = text.lower()
    blocks = [w for w in BLOCK if w.lower() in low]
    warns = [w for w in WARN if w != "0元" and w.lower() in low]
    if re.search(r"(?<![0-9])0元", text):
        warns.append("0元")
    if CONTACT_RE.search(text):
        blocks.append("疑似联系方式")
    if price is not None and title_price is not None and float(price) != float(title_price):
        blocks.append(f"标题价{title_price}与售价{price}不一致")
    if "平台担保" not in text and "闲鱼担保" not in text and "担保交易" not in text:
        warns.append("未写平台担保交易")
    if len(title) > 30:
        warns.append(f"标题{len(title)}字偏长,前15字放核心服务词")
    verdict = "拦截" if blocks else ("警告" if warns else "可发布")
    return {"verdict": verdict, "block": blocks, "warn": warns}

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    kw = {}
    it = iter(sys.argv[1:])
    for a in it:
        if a == "--price": kw["price"] = next(it)
        elif a == "--title-price": kw["title_price"] = next(it)
    if not args:
        print(__doc__); sys.exit(2)
    r = check(args[0], args[1] if len(args) > 1 else "", **kw)
    print(r["verdict"], "| 拦截:", "、".join(r["block"]) or "无", "| 警告:", "、".join(r["warn"]) or "无")
    sys.exit(1 if r["block"] else (2 if r["warn"] else 0))
