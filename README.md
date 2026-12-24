# 可乐50个原创中文技能

一套中文原创的 AI 智能体技能库：赚钱接单、抖音做片、求职、模型部署与省额度、通用工具，每类10个，共50个。每个技能含 `SKILL.md`（用途/输入/步骤/输出/红线）与无密钥自测 `selftest.py`。

## 使用方法

把 `skills/` 下任意技能目录复制到你的智能体技能目录，或直接阅读 `SKILL.md` 按步骤执行。运行自测：

```bash
python3 skills/<技能目录>/selftest.py
```

## 技能清单

### 赚钱接单（1-10）

- `kele_orig_01_quote_loss_guard` — 报价防亏（kele_orig_01_quote_loss_guard）
- `kele_orig_02_client_brief_clarify` — 客户需求澄清（kele_orig_02_client_brief_clarify）
- `kele_orig_03_sample_close` — 样片成交（kele_orig_03_sample_close）
- `kele_orig_04_xianyu_title_optimize` — 闲鱼标题优化（kele_orig_04_xianyu_title_optimize）
- `kele_orig_05_dm_followup_rhythm` — 私信跟进节奏（kele_orig_05_dm_followup_rhythm）
- `kele_orig_06_delivery_acceptance` — 交付验收清单（kele_orig_06_delivery_acceptance）
- `kele_orig_07_revision_boundary` — 售后改稿边界（kele_orig_07_revision_boundary）
- `kele_orig_08_repeat_purchase_wake` — 复购唤醒（kele_orig_08_repeat_purchase_wake）
- `kele_orig_09_case_packaging` — 案例包装（kele_orig_09_case_packaging）
- `kele_orig_10_order_cost_accounting` — 订单成本核算（kele_orig_10_order_cost_accounting）

### 抖音做片（11-20）

- `kele_orig_11_three_second_hook` — 11 三秒钩子（抖音做片）
- `kele_orig_12_storyboard_rhythm` — 12 分镜节奏（抖音做片）
- `kele_orig_13_cover_copy` — 13 封面文案（抖音做片）
- `kele_orig_14_subtitle_safe_area` — 14 字幕安全区（抖音做片）
- `kele_orig_15_comment_interaction` — 15 评论互动（抖音做片）
- `kele_orig_16_topic_radar` — 16 选题雷达（抖音做片）
- `kele_orig_17_voiceover_script_structure` — 17 口播稿结构（抖音做片）
- `kele_orig_18_true_motion_qc` — 18 真动态质检（抖音做片）
- `kele_orig_19_pre_publish_check` — 19 发布前检查（抖音做片）
- `kele_orig_20_data_review` — 20 数据复盘（抖音做片）

### 求职（21-30）

- `kele_orig_21_job_match_score` — 21 岗位匹配评分
- `kele_orig_22_resume_tailoring` — 22 简历定制
- `kele_orig_23_greeting_script` — 23 打招呼话术
- `kele_orig_24_interview_prep` — 24 面试准备
- `kele_orig_25_portfolio_organize` — 25 作品集整理
- `kele_orig_26_salary_social_ask` — 26 薪资社保询问
- `kele_orig_27_application_ledger_dedup` — 27 投递台账防重复
- `kele_orig_28_reply_triage` — 28 招聘回复分级
- `kele_orig_29_company_check` — 29 公司核查
- `kele_orig_30_onboarding_checklist` — 30 入职清单

### 模型部署与省额度（31-40）

- `kele_orig_31_model_routing_triage` — 31 模型路由分诊（创新原创中文技能，2026-12-24，分片4-部署/省额度）
- `kele_orig_32_free_quota_ledger` — 32 免费额度台账（创新原创中文技能，2026-12-24，分片4-部署/省额度）
- `kele_orig_33_rate_limit_backoff` — 33 限流退避（创新原创中文技能，2026-12-24，分片4-部署/省额度）
- `kele_orig_34_prompt_compression_fidelity` — 34 提示词压缩保真（创新原创中文技能，2026-12-24，分片4-部署/省额度）
- `kele_orig_35_semantic_cache` — 35 语义缓存（创新原创中文技能，2026-12-24，分片4-部署/省额度）
- `kele_orig_36_model_eval_gate` — 36 模型评估门禁（创新原创中文技能，2026-12-24，分片4-部署/省额度）
- `kele_orig_37_local_small_model_selection` — 37 本地小模型选型（创新原创中文技能，2026-12-24，分片4-部署/省额度）
- `kele_orig_38_browser_tool_selection` — 38 浏览器工具选型（创新原创中文技能，2026-12-24，分片4-部署/省额度）
- `kele_orig_39_secret_safety` — 39 密钥安全（创新原创中文技能，2026-12-24，分片4-部署/省额度）
- `kele_orig_40_route_health_monitor` — 40 线路健康监控（创新原创中文技能，2026-12-24，分片4-部署/省额度）

### 通用工具（41-50）

- `kele_orig_41_doc_cleaning` — 41 文档清洗
- `kele_orig_42_sheet_calc` — 42 表格核算
- `kele_orig_43_meeting_notes` — 43 会议纪要
- `kele_orig_44_news_brief` — 44 新闻简报
- `kele_orig_45_study_cards` — 45 学习卡片
- `kele_orig_46_decision_thinking` — 46 决策思维
- `kele_orig_47_time_management` — 47 时间管理
- `kele_orig_48_file_archiving` — 48 文件归档
- `kele_orig_49_image_prompt` — 49 图片提示词
- `kele_orig_50_voice_script_polish` — 50 语音稿打磨

## 原则

- 中文原创，不复制上游项目文本；
- 不含任何密钥、账号或个人联系方式；
- 只走合法官方渠道，不刷量、不搬运、不编造数字；
- 付费、登录、发布、收款等动作须本人确认。

## 许可证

MIT，见 LICENSE。
