# 一句话自动化 · 可乐原创中文技能(精简版)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**一句话丢进来,执行单拿出去。** 不会编程也能用:自动分诊赚钱接单/抖音做片/求职/部署/办公,
先问清缺项、排六阶段流水线、报价防亏、红线直接拦截、跟进日期自动排好。

## 30秒上手(先跑旗舰,别先翻1144个)
```bash
git clone https://github.com/dzllzd77/kele-50-original-skills.git
cd kele-50-original-skills
python3 skills/kele_auto_1141_one_sentence_automation/scripts/autoflow.py "客户要66元宣传片,明天交" --price 66 --hours 1.5
python3 skills/kele_auto_1141_one_sentence_automation/selftest.py   # 65/65 PASS
```
批量:每行一个任务存 tasks.txt → `autoflow.py --batch tasks.txt --out 执行单.md`
给智能体接力:加 `--json`。

它拦什么:保证金/刷单/垫付/私下转账/刷量买粉/搬运/泄露密钥——命中直接停。
它不代决什么:付费、绑卡、签约、收款、发布、面试入职——标出来等本人确认。

## 上架合规门禁(2026-12-24闲鱼处罚教训)
三件服务商品因标题含"Muse AI 代下单"被判违禁信息(疑似引流),全部下架+限制发布7天。
新增1142平台上架合规门禁(可运行检查脚本)/1143处罚申诉与复盘/1144合规标题文案改写,
04闲鱼标题优化同步强化。发布前先扫:
```bash
python3 skills/kele_innov_1142_platform_listing_compliance_gate/scripts/listing_gate.py "本地商家宣传片制作30秒66元试单" "成片与封面,平台担保交易" --price 66 --title-price 66
```

## 精简结构(不再堆数量)
默认只看 **1旗舰 + 30精选**(五线各6,清单见 [SLIM.md](SLIM.md));
核心方法论30、精选扩展170按需取;820个模板灵感库降为归档层,查 index.json 单个取,
不全量加载烧上下文。完整库1144个目录,分层数字诚实报,见 SLIM.md。

## 验证边界
旗舰脚本自测17项(分类/红线/报价/跟进/确认闸)全过;全库格式与自测见
`python3 check_all.py --run-selftests`。自测证明示例逻辑,不等于真实任务效果,
重要交付请人工复核。不保证赚钱/涨粉。

## 许可证
MIT,全部开源。技能文本为中文原创,方法论来源见 SOURCES.md。
