# 可乐170个原创中文技能

一套中文原创的 AI 智能体技能库：赚钱接单、抖音做片、求职、模型部署与省额度、通用工具，每类10个，共170个。每个技能含 `SKILL.md`（用途/输入/步骤/输出/红线）与无密钥自测 `selftest.py`。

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

## 更新：共170个原创中文技能，冲1000

新增 51-70（20个）与 101-200（100个），与原有 50 个合计 170 个原创中文技能，目标冲1000个。每条带自测。

新增技能目录（120个）：

- `skills/kele_innov_101_merchant_storefront_photo_plan`
- `skills/kele_innov_102_restaurant_new_dish_launch`
- `skills/kele_innov_103_beauty_salon_appointment_funnel`
- `skills/kele_innov_104_fitness_trial_class_offer`
- `skills/kele_innov_105_promo_film_15s_cutdown`
- `skills/kele_innov_106_promo_film_voice_casting`
- `skills/kele_innov_107_ppt_data_storyline`
- `skills/kele_innov_108_ppt_speaker_notes`
- `skills/kele_innov_109_resume_ats_keyword`
- `skills/kele_innov_110_resume_quantify_achievements`
- `skills/kele_innov_111_ai_service_faq_tuning`
- `skills/kele_innov_112_ai_service_escalation`
- `skills/kele_innov_113_ecommerce_title_selling_points`
- `skills/kele_innov_114_ecommerce_detail_page_structure`
- `skills/kele_innov_115_ecommerce_review_reply`
- `skills/kele_innov_116_office_excel_dashboard`
- `skills/kele_innov_117_office_word_template`
- `skills/kele_innov_118_office_pdf_form_fill`
- `skills/kele_innov_119_merchant_groupbuy_page`
- `skills/kele_innov_120_client_monthly_report`
- `skills/kele_innov_121_hook_ab_variant`
- `skills/kele_innov_122_storyboard_shotlist_timing`
- `skills/kele_innov_123_true_motion_prompt_chain`
- `skills/kele_innov_124_voiceover_pacing_breath`
- `skills/kele_innov_125_subtitle_semantic_break`
- `skills/kele_innov_126_cover_thumbnail_contrast`
- `skills/kele_innov_127_topic_series_planning`
- `skills/kele_innov_128_retention_curve_review`
- `skills/kele_innov_129_comment_seed_question`
- `skills/kele_innov_130_live_clip_highlight`
- `skills/kele_innov_131_opening_visual_proof`
- `skills/kele_innov_132_broll_matching`
- `skills/kele_innov_133_music_beat_cutting`
- `skills/kele_innov_134_dialogue_duet_script`
- `skills/kele_innov_135_product_demo_shot`
- `skills/kele_innov_136_caption_keyword_highlight`
- `skills/kele_innov_137_publish_window_test`
- `skills/kele_innov_138_audience_persona_angle`
- `skills/kele_innov_139_remake_iteration_log`
- `skills/kele_innov_140_loop_ending_design`
- `skills/kele_innov_141_ai_product_ops_resume_angle`
- `skills/kele_innov_142_ai_app_ops_case_story`
- `skills/kele_innov_143_aigc_portfolio_evidence_chain`
- `skills/kele_innov_144_ai_sales_ops_pipeline_talk`
- `skills/kele_innov_145_ai_newmedia_ops_calendar_proof`
- `skills/kele_innov_146_ai_design_creation_brief`
- `skills/kele_innov_147_jd_keyword_mirror_no_fabrication`
- `skills/kele_innov_148_six_direction_routing`
- `skills/kele_innov_149_shanghai_location_commute_filter`
- `skills/kele_innov_150_double_rest_social_security_verify`
- `skills/kele_innov_151_recruiter_first_reply_30s`
- `skills/kele_innov_152_interview_story_star_ai`
- `skills/kele_innov_153_portfolio_3min_walkthrough`
- `skills/kele_innov_154_offer_compare_total_package`
- `skills/kele_innov_155_salary_negotiation_anchor`
- `skills/kele_innov_156_company_risk_redflag_scan`
- `skills/kele_innov_157_application_batch_rhythm`
- `skills/kele_innov_158_reply_sla_followup_ladder`
- `skills/kele_innov_159_interview_question_bank_six`
- `skills/kele_innov_160_onboarding_first_week_plan`
- `skills/kele_innov_161_tiered_fallback_chain`
- `skills/kele_innov_162_task_quota_budget`
- `skills/kele_innov_163_request_dedup_idempotency`
- `skills/kele_innov_164_context_window_slicing`
- `skills/kele_innov_165_streaming_early_stop`
- `skills/kele_innov_166_batch_request_merging`
- `skills/kele_innov_167_cache_freshness_invalidation`
- `skills/kele_innov_168_golden_eval_dataset`
- `skills/kele_innov_169_shadow_ab_evaluation`
- `skills/kele_innov_170_local_quantization_choice`
- `skills/kele_innov_171_local_inference_tuning`
- `skills/kele_innov_172_browser_session_reuse`
- `skills/kele_innov_173_page_snapshot_diff`
- `skills/kele_innov_174_quota_expiry_calendar`
- `skills/kele_innov_175_key_rotation_leak_response`
- `skills/kele_innov_176_health_probe_synthetic`
- `skills/kele_innov_177_cost_per_deliverable`
- `skills/kele_innov_178_latency_budget_slo`
- `skills/kele_innov_179_token_preflight_estimator`
- `skills/kele_innov_180_offline_degradation_mode`
- `skills/kele_innov_181_doc_version_diff`
- `skills/kele_innov_182_sheet_formula_audit`
- `skills/kele_innov_183_meeting_action_tracker`
- `skills/kele_innov_184_news_cross_check`
- `skills/kele_innov_185_study_mistake_review`
- `skills/kele_innov_186_decision_premortem`
- `skills/kele_innov_187_time_block_planner`
- `skills/kele_innov_188_file_naming_rule`
- `skills/kele_innov_189_image_prompt_negative`
- `skills/kele_innov_190_voice_pacing_rhythm`
- `skills/kele_innov_191_data_outlier_cleaning`
- `skills/kele_innov_192_report_chart_selection`
- `skills/kele_innov_193_doc_toc_anchor`
- `skills/kele_innov_194_sheet_pivot_design`
- `skills/kele_innov_195_meeting_agenda_control`
- `skills/kele_innov_196_news_headline_fact`
- `skills/kele_innov_197_reading_notes_action`
- `skills/kele_innov_198_decision_weighted_score`
- `skills/kele_innov_199_batch_rename_preview`
- `skills/kele_innov_200_report_exec_summary`
- `skills/kele_orig_51_package_upsell_ladder`
- `skills/kele_orig_52_client_triage_filter`
- `skills/kele_orig_53_capacity_schedule_promise`
- `skills/kele_orig_54_review_referral_engine`
- `skills/kele_orig_55_audio_music_sync`
- `skills/kele_orig_56_character_consistency`
- `skills/kele_orig_57_vertical_composition_camera`
- `skills/kele_orig_58_series_follow_collection`
- `skills/kele_orig_59_test_task_boundary`
- `skills/kele_orig_60_referral_ask`
- `skills/kele_orig_61_channel_review`
- `skills/kele_orig_62_post_interview_followup`
- `skills/kele_orig_63_output_budget_guard`
- `skills/kele_orig_64_batch_coalescing_offpeak`
- `skills/kele_orig_65_context_tiering_summary`
- `skills/kele_orig_66_retry_cost_gate`
- `skills/kele_orig_67_link_triage`
- `skills/kele_orig_68_layered_summary`
- `skills/kele_orig_69_faq_builder`
- `skills/kele_orig_70_checklist_builder`
