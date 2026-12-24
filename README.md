# 可乐原创中文技能库（180个）

中文 AI 智能体技能库，共 **180 个**技能：编号 1–70（kele_orig）+ 101–210（kele_innov）。
**编号跳号说明**：71–100 为预留段（原计划第二批原创，未发布），故从70跳到101，非缺失。
早期版本为五类每类10个共50个，后扩展至180个，本README以180为准。
每个技能含 `SKILL.md`（frontmatter name/description + 用途/步骤/红线）与无密钥自测 `selftest.py`。自测验证结构与示例逻辑，不等于真实场景效果验证，重要任务请人工复核。

## 检查
```bash
python3 check_all.py   # 全库规范检查
python3 case_tests.py  # 高价值技能真实案例测试
python3 skills/<技能目录>/selftest.py
```

## 个人配置参数化
文中价格、地区、称呼等为作者场景示例，使用时替换为你的参数（报价/城市/平台），不要照搬数字。

## 技能索引（按任务分组）

### 赚钱接单（1–10）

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

### 抖音做片（11–20）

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

### 求职（21–30）

- `kele_orig_21_job_match_score` — 创新原创中文技能21：岗位匹配评分（求职方向，2026-12-24）
- `kele_orig_22_resume_tailoring` — 创新原创中文技能22：简历定制（求职方向，2026-12-24）
- `kele_orig_23_greeting_script` — 创新原创中文技能23：打招呼话术（求职方向，2026-12-24）
- `kele_orig_24_interview_prep` — 创新原创中文技能24：面试准备（求职方向，2026-12-24）
- `kele_orig_25_portfolio_organize` — 创新原创中文技能25：作品集整理（求职方向，2026-12-24）
- `kele_orig_26_salary_social_ask` — 创新原创中文技能26：薪资社保询问（求职方向，2026-12-24）
- `kele_orig_27_application_ledger_dedup` — 创新原创中文技能27：投递台账防重复（求职方向，2026-12-24）
- `kele_orig_28_reply_triage` — 创新原创中文技能28：招聘回复分级（求职方向，2026-12-24）
- `kele_orig_29_company_check` — 创新原创中文技能29：公司核查（求职方向，2026-12-24）
- `kele_orig_30_onboarding_checklist` — 创新原创中文技能30：入职清单（求职方向，2026-12-24）

### 模型部署与省额度（31–40）

- `kele_orig_31_model_routing_triage` — 按任务类型、复杂度、商用属性与额度把请求分诊到合适的合法模型线路，粗活走免费档、要害活双审，失败跨厂商降级不原地重试。
- `kele_orig_32_free_quota_ledger` — 把各官方免费线路的额度、重置周期、到期日、商用属性与状态记成一本可核对的台账，报数以脚本计数为准，过期先复核官方页。
- `kele_orig_33_rate_limit_backoff` — 遇到 429/限流/配额不足时按规则退避、切换或停手：尊重 Retry-After、指数退避加抖动、同厂商不连环重试、硬限流直接停该线路。
- `kele_orig_34_prompt_compression_fidelity` — 把长提示词与长上下文压短省额度，但关键事实、数字、约束、输出格式一字不丢；压完用保真清单逐项核对，核不过不发送。
- `kele_orig_35_semantic_cache` — 意思相同的问题复用已验证答案省额度：相似度门槛、时效过期、商用隔离、易变事实不缓存，命中也要标来源与日期。
- `kele_orig_36_model_eval_gate` — 新线路或新模型上线前过评估门禁：固定小题集测准确、格式、延迟与红线，达标才进路由，不达标只作观察不接活。
- `kele_orig_37_local_small_model_selection` — 在有限内存的沙盒或本机选本地小模型：先算内存账、定上下文与线程、实测速度，再决定承担哪类粗活，不硬塞大模型卡死机器。
- `kele_orig_38_browser_tool_selection` — 按任务选最轻的网页工具：能搜索解决不抓页、能抓页解决不开浏览器、必须登录点击才开云端浏览器，2 路同步上限内排队接力。
- `kele_orig_39_secret_safety` — 密钥全生命周期纪律：只进安全存储、聊天出现即按泄露处理、日志台账代码零密钥、疑似泄露先禁用轮换再继续，绝不复述原文。
- `kele_orig_40_route_health_monitor` — 持续盯各模型线路的成功率、延迟与限流信号，红黄绿分级、连续失败熔断切备选、恢复后小流量验证再回主路。

### 通用工具（41–50）

- `kele_orig_41_doc_cleaning` — 文档清洗（创新原创中文技能41，通用工具方向）
- `kele_orig_42_sheet_calc` — 表格核算（创新原创中文技能42，通用工具方向）
- `kele_orig_43_meeting_notes` — 会议纪要（创新原创中文技能43，通用工具方向）
- `kele_orig_44_news_brief` — 新闻简报（创新原创中文技能44，通用工具方向）
- `kele_orig_45_study_cards` — 学习卡片（创新原创中文技能45，通用工具方向）
- `kele_orig_46_decision_thinking` — 决策思维（创新原创中文技能46，通用工具方向）
- `kele_orig_47_time_management` — 时间管理（创新原创中文技能47，通用工具方向）
- `kele_orig_48_file_archiving` — 文件归档（创新原创中文技能48，通用工具方向）
- `kele_orig_49_image_prompt` — 图片提示词（创新原创中文技能49，通用工具方向）
- `kele_orig_50_voice_script_polish` — 语音稿打磨（创新原创中文技能50，通用工具方向）

### 扩展原创（51–70）

- `kele_orig_51_package_upsell_ladder` — 套餐升档设计（创新原创中文技能51，赚钱接单类）：把试单做成升档阶梯，每档只多解决一个问题，客户自己选档不硬推。
- `kele_orig_52_client_triage_filter` — 客户分级筛选（创新原创中文技能52，赚钱接单类）：接单前用四维打分筛掉高风险客户，精力只花在能成交、能交付、能回款的人身上。
- `kele_orig_53_capacity_schedule_promise` — 排单与工期承诺（创新原创中文技能53，赚钱接单类）：先算产能再承诺交期，防超卖、延期与多单撞车，急单有明码加急规则。
- `kele_orig_54_review_referral_engine` — 好评与转介绍获取（创新原创中文技能54，赚钱接单类）：交付满意后合规邀评、给转介绍一个顺手理由，不刷评不返现买评。
- `kele_orig_55_audio_music_sync` — 55 配音配乐声画契合（抖音做片）
- `kele_orig_56_character_consistency` — 56 人物一致性锁定（抖音做片）
- `kele_orig_57_vertical_composition_camera` — 57 竖屏构图运镜设计（抖音做片）
- `kele_orig_58_series_follow_collection` — 58 系列追更合集编排（抖音做片）
- `kele_orig_59_test_task_boundary` — 创新原创中文技能59：笔试作业边界评估（求职类，2026-12-24）
- `kele_orig_60_referral_ask` — 创新原创中文技能60：内推转介绍请求（求职类，2026-12-24）
- `kele_orig_61_channel_review` — 创新原创中文技能61：求职渠道效果复盘（求职类，2026-12-24）
- `kele_orig_62_post_interview_followup` — 创新原创中文技能62：面试后感谢跟进（求职类，2026-12-24）
- `kele_orig_63_output_budget_guard` — 调用前给每次生成定输出词元预算与截断策略，用长度上限、结构约束和分段续写防止长输出吃光免费额度、截断丢尾。
- `kele_orig_64_batch_coalescing_offpeak` — 把零散小请求合并去重、攒批并排到额度重置后的离峰窗口执行，减少按次计费的浪费与高峰限流撞车。
- `kele_orig_65_context_tiering_summary` — 长会话上下文分热温冷三层，冷层滚动摘要、温层按需检索，只把必要上下文送进每次调用，省输入词元不丢关键事实。
- `kele_orig_66_retry_cost_gate` — 给每次重试设成本闸门与幂等键，失败先本地修复、断点续跑只补缺失部分，防止重试把免费额度重复烧掉。
- `kele_orig_67_link_triage` — 链接收藏分诊（创新原创中文技能67，通用工具方向）：把一堆收藏链接去重、分类、排优先级，产出可执行的阅读/处理队列
- `kele_orig_68_layered_summary` — 分层摘要（创新原创中文技能68，通用工具方向）：把长文本压成一句话版、三点版、详细版三层，数字与结论可回溯原文
- `kele_orig_69_faq_builder` — 常见问答整理（创新原创中文技能69，通用工具方向）：把零散咨询记录整理成可复用的问答库，近似问题合并、答案口径统一
- `kele_orig_70_checklist_builder` — 操作清单生成（创新原创中文技能70，通用工具方向）：把一件要做的事拆成可勾选的执行清单，每步有完成标准与卡点预案

### 创新应用（101–200）

- `kele_innov_101_merchant_storefront_photo_plan` — 本地商家门头与店内拍摄清单：给本地商家一份照着拍就能用的门头拍摄与店内素材清单，补齐获客片缺的真实画面。
- `kele_innov_102_restaurant_new_dish_launch` — 餐饮新品上新获客包：把一道新菜做成上新预告、到店理由和点单话术三件套，帮餐饮店把新品卖出去。
- `kele_innov_103_beauty_salon_appointment_funnel` — 美业预约转化话术：把美甲美睫皮肤管理等咨询对话改成能约上时间的预约话术，减少聊完没下文。
- `kele_innov_104_fitness_trial_class_offer` — 健身体验课邀约转化：为健身房/私教工作室设计体验课邀约页与跟进话术，把围观者变成到店体验者。
- `kele_innov_105_promo_film_15s_cutdown` — 宣传片15秒信息流裁切版：把长宣传片裁成15秒信息流版，前3秒讲清卖点，结尾留明确行动指令。
- `kele_innov_106_promo_film_voice_casting` — 宣传片配音选型与试听：按品类与受众给宣传片选配音音色、语速和情绪，并用同一句台词做试听对比。
- `kele_innov_107_ppt_data_storyline` — PPT数据故事线重构：把堆满数字的PPT重构成有结论、有对比、有行动建议的数据故事线。
- `kele_innov_108_ppt_speaker_notes` — PPT演讲者备注与讲稿：给每页PPT写能照着讲的备注讲稿，含转场句、时长分配和可能的提问预案。
- `kele_innov_109_resume_ats_keyword` — 简历ATS关键词对齐：把简历用词与目标岗位JD对齐，提高机器筛选通过率，同时保持经历真实。
- `kele_innov_110_resume_quantify_achievements` — 简历成果量化改写：把简历里空泛的工作描述改成有范围、有动作、有结果的量化表达，数字须本人确认。
- `kele_innov_111_ai_service_faq_tuning` — AI客服FAQ调优与未命中分析：分析AI客服答不上来的问题，补齐FAQ并优化问法覆盖，让客服越用越准。
- `kele_innov_112_ai_service_escalation` — AI客服转人工与情绪安抚：设计AI客服识别愤怒、投诉、退款等场景并体面转人工的规则与安抚话术。
- `kele_innov_113_ecommerce_title_selling_points` — 电商标题卖点分层：把电商商品标题按品类词、核心卖点、场景词分层重组，兼顾搜索与点击。
- `kele_innov_114_ecommerce_detail_page_structure` — 电商详情页结构排版：规划电商详情页的屏序与每屏任务，让顾客从心动到下单一路顺畅。
- `kele_innov_115_ecommerce_review_reply` — 电商差评回复与挽回：为电商差评写既解决问题又不激化矛盾的回复，并沉淀预防同类差评的清单。
- `kele_innov_116_office_excel_dashboard` — 办公Excel看板自动化交付：把散乱的业务表做成一页Excel看板，关键指标自动汇总，换数据即刷新。
- `kele_innov_117_office_word_template` — 办公Word模板规范化：把公司常用Word文档做成统一模板，标题、正文、表格、页眉页脚一次规范到位。
- `kele_innov_118_office_pdf_form_fill` — 办公PDF表单批量填写校验：把名单数据批量填入PDF表单并逐份校验，减少手工填写的错行错位。
- `kele_innov_119_merchant_groupbuy_page` — 团购套餐页文案设计：为本地商家设计团购套餐的档位、包含项与页面文案，让顾客一眼看懂值不值。
- `kele_innov_120_client_monthly_report` — 客户月度交付复盘报告：给长期客户一份月度交付复盘：做了什么、数据如何、下月做什么，支撑续约沟通。
- `kele_innov_121_hook_ab_variant` — 钩子AB变体实验——同一选题做两版前3秒钩子并公平对比完播（抖音做片进阶，编号121）
- `kele_innov_122_storyboard_shotlist_timing` — 分镜时长配比表——把脚本拆镜头并按信息密度分配秒数（抖音做片进阶，编号122）
- `kele_innov_123_true_motion_prompt_chain` — 真动态尾帧衔接链——用尾帧作下一段首帧保持真动态连续（抖音做片进阶，编号123）
- `kele_innov_124_voiceover_pacing_breath` — 配音语速气口校准——按字数与气口校准口播语速不赶不拖（抖音做片进阶，编号124）
- `kele_innov_125_subtitle_semantic_break` — 字幕语义断句——按语义完整断句避免字幕切碎意思（抖音做片进阶，编号125）
- `kele_innov_126_cover_thumbnail_contrast` — 封面小图可读性——封面在小图尺寸下仍能读清主标题（抖音做片进阶，编号126）
- `kele_innov_127_topic_series_planning` — 选题系列化规划——把单条选题扩成可追更的系列栏目（抖音做片进阶，编号127）
- `kele_innov_128_retention_curve_review` — 留存曲线复盘——定位完播曲线陡降点并归因改版（抖音做片进阶，编号128）
- `kele_innov_129_comment_seed_question` — 评论区种子问题——设计能引发真实讨论的置顶提问（抖音做片进阶，编号129）
- `kele_innov_130_live_clip_highlight` — 直播切片高光定位——从长直播中定位可独立成片的高光段（抖音做片进阶，编号130）
- `kele_innov_131_opening_visual_proof` — 开场视觉证据——开场3秒先给结果证据再讲过程（抖音做片进阶，编号131）
- `kele_innov_132_broll_matching` — 补镜素材匹配——为口播句逐句匹配合法补镜画面（抖音做片进阶，编号132）
- `kele_innov_133_music_beat_cutting` — 音乐卡点剪辑——让镜头切换落在授权音乐节拍上（抖音做片进阶，编号133）
- `kele_innov_134_dialogue_duet_script` — 双人对话脚本——一人分饰或双角色对话推动信息（抖音做片进阶，编号134）
- `kele_innov_135_product_demo_shot` — 产品演示镜头设计——用前后对比镜头演示产品价值（抖音做片进阶，编号135）
- `kele_innov_136_caption_keyword_highlight` — 字幕关键词高亮——只高亮每句一个关键词强化记忆（抖音做片进阶，编号136）
- `kele_innov_137_publish_window_test` — 发布时间窗口测试——在合规前提下测试不同发布时段表现（抖音做片进阶，编号137）
- `kele_innov_138_audience_persona_angle` — 受众画像选题角度——按具体受众痛点选选题切入角度（抖音做片进阶，编号138）
- `kele_innov_139_remake_iteration_log` — 改版迭代日志——记录每版改动与数据变化避免凭感觉重做（抖音做片进阶，编号139）
- `kele_innov_140_loop_ending_design` — 循环结尾设计——结尾呼应开头形成自然重播闭环（抖音做片进阶，编号140）
- `kele_innov_141_ai_product_ops_resume_angle` — 把同一段AI交付经历切成产品运营视角：用户问题、功能取舍、上线反馈，不编数据
- `kele_innov_142_ai_app_ops_case_story` — 用场景-流程-结果三段讲清AI应用运营案例，突出用智能体交付而非编程
- `kele_innov_143_aigc_portfolio_evidence_chain` — 为每件AIGC作品配提示词、分镜、迭代、成片四证，证明创作过程
- `kele_innov_144_ai_sales_ops_pipeline_talk` — 把线索、跟进、转化管道讲成销售运营能力，话术不带抖音数据
- `kele_innov_145_ai_newmedia_ops_calendar_proof` — 用选题日历、发布时间、复盘表证明新媒体运营节奏，不报粉丝数
- `kele_innov_146_ai_design_creation_brief` — 把设计需求拆成受众、风格、尺寸、交付格式四要素再生成
- `kele_innov_147_jd_keyword_mirror_no_fabrication` — 只镜像JD中自己真做过的关键词，缺失项标注待补不硬凑
- `kele_innov_148_six_direction_routing` — 按六方向给岗位打标分流，每岗只用对应版简历与话术
- `kele_innov_149_shanghai_location_commute_filter` — 投前核上海工作地点与通勤时长，异地岗标注远程可能再决定
- `kele_innov_150_double_rest_social_security_verify` — 用三问核验双休、社保缴纳、试用期规则，不凭JD猜测
- `kele_innov_151_recruiter_first_reply_30s` — 首回30秒内说清匹配点、可聊时间、附件位置，不带抖音数据
- `kele_innov_152_interview_story_star_ai` — 用情境任务行动结果讲AI交付故事，行动只写智能体协作
- `kele_innov_153_portfolio_3min_walkthrough` — 3分钟讲完一件作品：问题30秒过程90秒结果60秒
- `kele_innov_154_offer_compare_total_package` — 按月薪、社保、双休、通勤、成长五项对比Offer不只看月薪
- `kele_innov_155_salary_negotiation_anchor` — 用市场区间与匹配证据设锚，薪资确认须本人拍板
- `kele_innov_156_company_risk_redflag_scan` — 扫描收费培训、保证金、刷单、合同主体不清等红旗先拦下
- `kele_innov_157_application_batch_rhythm` — 分批投递并记录每站上限，触发频繁提示立即停该站
- `kele_innov_158_reply_sla_followup_ladder` — 已读未回按1天3天7天阶梯跟进，每次只补一个新信息
- `kele_innov_159_interview_question_bank_six` — 为六方向各备高频题与答题要点，英文硬要求岗跳过
- `kele_innov_160_onboarding_first_week_plan` — 入职首周做熟悉业务、交付小件、建立台账三件事
- `kele_innov_161_tiered_fallback_chain` — 三级路由降级链设计：为同一任务预设首选、等效、本地三级线路，失败自动降级不中断交付。
- `kele_innov_162_task_quota_budget` — 任务级额度预算分配：开工前给每个任务封顶词元与调用次数，超预算先请示不硬烧。
- `kele_innov_163_request_dedup_idempotency` — 请求去重与幂等键：相同输入只调用一次模型，重复点击或重试直接复用结果。
- `kele_innov_164_context_window_slicing` — 上下文窗口切片喂料：长文档切成带重叠的片段逐段处理，再合并结论省额度。
- `kele_innov_165_streaming_early_stop` — 流式输出早停省耗：流式生成一旦达到可用标准或跑偏立即停，少生成废词元。
- `kele_innov_166_batch_request_merging` — 批处理合并调用：把多个小请求合并成一次结构化调用，减少往返与固定开销。
- `kele_innov_167_cache_freshness_invalidation` — 缓存新鲜度与失效策略：给缓存设有效期与失效触发，避免用过期结果误导交付。
- `kele_innov_168_golden_eval_dataset` — 黄金评估集构建：用固定优质样本集回归测试换模型/换提示词不掉质量。
- `kele_innov_169_shadow_ab_evaluation` — 影子流量A/B评估：新线路只影子跑不交付，与现行结果对比后再切换。
- `kele_innov_170_local_quantization_choice` — 本地小模型量化选型：按内存与任务选量化档位，本地跑得动又不牺牲可用性。
- `kele_innov_171_local_inference_tuning` — 本地推理线程与上下文调优：调线程、上下文、批大小让本地模型稳速不爆内存。
- `kele_innov_172_browser_session_reuse` — 浏览器会话复用提速：复用已登录会话与页面状态，减少重复登录与等待。
- `kele_innov_173_page_snapshot_diff` — 页面快照差分提取：只提取页面变化部分喂模型，整页不重复消耗。
- `kele_innov_174_quota_expiry_calendar` — 免费额度到期日历：把各线路额度重置与到期排成日历，到期前优先用完。
- `kele_innov_175_key_rotation_leak_response` — 密钥轮换与泄露处置：密钥疑似泄露时立即停用、轮换、排查影响范围。
- `kele_innov_176_health_probe_synthetic` — 线路健康合成拨测：定时用最小请求探活各线路，故障提前切换。
- `kele_innov_177_cost_per_deliverable` — 单交付成本核算进阶：把词元、时间、返工折成单件成本，报价不亏本。
- `kele_innov_178_latency_budget_slo` — 延迟预算与超时分级：给每步设延迟预算，慢线路自动让位快线路。
- `kele_innov_179_token_preflight_estimator` — 词元预检估算器：调用前估算输入输出词元，超限先压缩或拆分。
- `kele_innov_180_offline_degradation_mode` — 离线降级交付模式：断网或额度耗尽时用本地模板与小模型保底交付。
- `kele_innov_181_doc_version_diff` — 文档版本比对与变更说明（创新原创中文技能181，通用工具与生活办公进阶）
- `kele_innov_182_sheet_formula_audit` — 表格公式审计（创新原创中文技能182，通用工具与生活办公进阶）
- `kele_innov_183_meeting_action_tracker` — 会议行动项追踪（创新原创中文技能183，通用工具与生活办公进阶）
- `kele_innov_184_news_cross_check` — 新闻多源交叉核验（创新原创中文技能184，通用工具与生活办公进阶）
- `kele_innov_185_study_mistake_review` — 学习错题本复盘（创新原创中文技能185，通用工具与生活办公进阶）
- `kele_innov_186_decision_premortem` — 决策预演与失败复盘前置（创新原创中文技能186，通用工具与生活办公进阶）
- `kele_innov_187_time_block_planner` — 时间块日程排程（创新原创中文技能187，通用工具与生活办公进阶）
- `kele_innov_188_file_naming_rule` — 文件命名与归档规则设计（创新原创中文技能188，通用工具与生活办公进阶）
- `kele_innov_189_image_prompt_negative` — 图片提示词负面词与约束清单（创新原创中文技能189，通用工具与生活办公进阶）
- `kele_innov_190_voice_pacing_rhythm` — 语音稿口播节奏标注（创新原创中文技能190，通用工具与生活办公进阶）
- `kele_innov_191_data_outlier_cleaning` — 数据清洗异常值处理（创新原创中文技能191，通用工具与生活办公进阶）
- `kele_innov_192_report_chart_selection` — 报告图表选型（创新原创中文技能192，通用工具与生活办公进阶）
- `kele_innov_193_doc_toc_anchor` — 长文档目录与锚点整理（创新原创中文技能193，通用工具与生活办公进阶）
- `kele_innov_194_sheet_pivot_design` — 表格透视汇总设计（创新原创中文技能194，通用工具与生活办公进阶）
- `kele_innov_195_meeting_agenda_control` — 会议议程设计与控场（创新原创中文技能195，通用工具与生活办公进阶）
- `kele_innov_196_news_headline_fact` — 新闻标题与事实分离（创新原创中文技能196，通用工具与生活办公进阶）
- `kele_innov_197_reading_notes_action` — 读书笔记转行动清单（创新原创中文技能197，通用工具与生活办公进阶）
- `kele_innov_198_decision_weighted_score` — 决策权重打分表（创新原创中文技能198，通用工具与生活办公进阶）
- `kele_innov_199_batch_rename_preview` — 文件批量重命名预览与回滚（创新原创中文技能199，通用工具与生活办公进阶）
- `kele_innov_200_report_exec_summary` — 报告执行摘要写作（创新原创中文技能200，通用工具与生活办公进阶）

## 许可证
MIT，见 LICENSE。


### GitHub优秀项目方法论转化（201–210，2026-12-24新增）
学 superpowers / mattpocock/skills / addyosmani/agent-skills / anthropics/skills / last30days / humanizer / security-audit / marketingskills 方法论（许可证已核，MIT/Apache-2.0，只学方法不照抄），中文原创转化，连成规格→澄清→切片→验收→审计→发布整体。每技能自测≥8项含红线拦截与去重。

- `kele_innov_201_spec_before_build` — 先规格后动手
- `kele_innov_202_grill_clarify_gate` — 追问澄清门禁
- `kele_innov_203_small_slice_delivery` — 小切片交付
- `kele_innov_204_evidence_verify_gate` — 证据验收门禁
- `kele_innov_205_progressive_disclosure_skill` — 渐进披露技能设计
- `kele_innov_206_recent_signal_research` — 近30天信号调研
- `kele_innov_207_humanize_zh_copy` — 中文去AI味
- `kele_innov_208_light_security_audit` — 轻量安全审计
- `kele_innov_209_conversion_copy_test` — 转化文案实验
- `kele_innov_210_lifecycle_ship_checklist` — 全生命周期发布清单
