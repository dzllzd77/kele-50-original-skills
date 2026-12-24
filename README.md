# 可乐原创中文技能库（1000个）

中文AI智能体技能库，共 **1000个**：编号1-1000连续无缺号。
组成：原有180个（1-70+101-210）+新增820个（71-100补齐预留段+211-1000，41个行业域x20种任务）。
学GitHub优秀项目方法论（MIT/Apache，只学方法不照抄），全部MIT开源。
每个技能含`SKILL.md`与无密钥自测`selftest.py`。技能本体是**指导文本（提示词/流程清单）**，不是已实现的自动化程序；执行依赖模型与使用者判断，重要任务人工复核。
价格、地区、称呼为作者场景参数示例，使用时替换为你的参数，不要照搬数字；求职筛选偏好按自身情况调整，能力描述如实写清与AI协作边界。

## 验证分三层（不要混为一谈）
1. **格式检查通过**：`python3 check_all.py`查frontmatter、name与目录一致、必需章节、selftest存在、无恒真断言。只证明文档形式合规。
2. **示例逻辑通过**：`python3 check_all.py --run-selftests`逐个运行全部自测；`python3 case_tests.py`跑6个技能的端到端行为样例（含岗位75/55分档边界、保证金拦截）。只证明文档约定与示例逻辑自洽。
3. **真实任务效果**：尚未做系统化真实场景评估。自测/样例通过≠模型在真实输入下稳定产出好结果，使用前请在自己的场景试跑并复核。

```bash
python3 check_all.py                  # 第1层：格式检查
python3 check_all.py --run-selftests  # 第2层：运行全部自测
python3 case_tests.py                 # 第2层：6个技能行为样例
python3 skills/<技能目录>/selftest.py
```

## 本批新增索引(820个,按域分组)

### 本地餐饮

- `kele_innov_071_restaurant_clarify` — 本地餐饮需求澄清
- `kele_innov_072_restaurant_spec` — 本地餐饮规格编写
- `kele_innov_073_restaurant_quote` — 本地餐饮报价估算
- `kele_innov_074_restaurant_schedule` — 本地餐饮排期计划
- `kele_innov_075_restaurant_materials` — 本地餐饮素材清单
- `kele_innov_076_restaurant_draft` — 本地餐饮初稿生成
- `kele_innov_077_restaurant_qc` — 本地餐饮质量检查
- `kele_innov_078_restaurant_accept` — 本地餐饮证据验收
- `kele_innov_079_restaurant_communicate` — 本地餐饮客户沟通
- `kele_innov_080_restaurant_deliver` — 本地餐饮交付打包
- `kele_innov_081_restaurant_review` — 本地餐饮复盘改进
- `kele_innov_082_restaurant_risk` — 本地餐饮风险排查
- `kele_innov_083_restaurant_data_review` — 本地餐饮数据复盘
- `kele_innov_084_restaurant_copy` — 本地餐饮文案优化
- `kele_innov_085_restaurant_automation` — 本地餐饮流程自动化
- `kele_innov_086_restaurant_template` — 本地餐饮模板沉淀
- `kele_innov_087_restaurant_case` — 本地餐饮案例包装
- `kele_innov_088_restaurant_followup` — 本地餐饮跟进提醒
- `kele_innov_089_restaurant_cost` — 本地餐饮成本核算
- `kele_innov_090_restaurant_publish` — 本地餐饮发布清单
### 美业门店

- `kele_innov_091_beauty_clarify` — 美业门店需求澄清
- `kele_innov_092_beauty_spec` — 美业门店规格编写
- `kele_innov_093_beauty_quote` — 美业门店报价估算
- `kele_innov_094_beauty_schedule` — 美业门店排期计划
- `kele_innov_095_beauty_materials` — 美业门店素材清单
- `kele_innov_096_beauty_draft` — 美业门店初稿生成
- `kele_innov_097_beauty_qc` — 美业门店质量检查
- `kele_innov_098_beauty_accept` — 美业门店证据验收
- `kele_innov_099_beauty_communicate` — 美业门店客户沟通
- `kele_innov_100_beauty_deliver` — 美业门店交付打包
- `kele_innov_211_beauty_review` — 美业门店复盘改进
- `kele_innov_212_beauty_risk` — 美业门店风险排查
- `kele_innov_213_beauty_data_review` — 美业门店数据复盘
- `kele_innov_214_beauty_copy` — 美业门店文案优化
- `kele_innov_215_beauty_automation` — 美业门店流程自动化
- `kele_innov_216_beauty_template` — 美业门店模板沉淀
- `kele_innov_217_beauty_case` — 美业门店案例包装
- `kele_innov_218_beauty_followup` — 美业门店跟进提醒
- `kele_innov_219_beauty_cost` — 美业门店成本核算
- `kele_innov_220_beauty_publish` — 美业门店发布清单
### 健身教练

- `kele_innov_221_fitness_clarify` — 健身教练需求澄清
- `kele_innov_222_fitness_spec` — 健身教练规格编写
- `kele_innov_223_fitness_quote` — 健身教练报价估算
- `kele_innov_224_fitness_schedule` — 健身教练排期计划
- `kele_innov_225_fitness_materials` — 健身教练素材清单
- `kele_innov_226_fitness_draft` — 健身教练初稿生成
- `kele_innov_227_fitness_qc` — 健身教练质量检查
- `kele_innov_228_fitness_accept` — 健身教练证据验收
- `kele_innov_229_fitness_communicate` — 健身教练客户沟通
- `kele_innov_230_fitness_deliver` — 健身教练交付打包
- `kele_innov_231_fitness_review` — 健身教练复盘改进
- `kele_innov_232_fitness_risk` — 健身教练风险排查
- `kele_innov_233_fitness_data_review` — 健身教练数据复盘
- `kele_innov_234_fitness_copy` — 健身教练文案优化
- `kele_innov_235_fitness_automation` — 健身教练流程自动化
- `kele_innov_236_fitness_template` — 健身教练模板沉淀
- `kele_innov_237_fitness_case` — 健身教练案例包装
- `kele_innov_238_fitness_followup` — 健身教练跟进提醒
- `kele_innov_239_fitness_cost` — 健身教练成本核算
- `kele_innov_240_fitness_publish` — 健身教练发布清单
### 房产中介

- `kele_innov_241_realestate_clarify` — 房产中介需求澄清
- `kele_innov_242_realestate_spec` — 房产中介规格编写
- `kele_innov_243_realestate_quote` — 房产中介报价估算
- `kele_innov_244_realestate_schedule` — 房产中介排期计划
- `kele_innov_245_realestate_materials` — 房产中介素材清单
- `kele_innov_246_realestate_draft` — 房产中介初稿生成
- `kele_innov_247_realestate_qc` — 房产中介质量检查
- `kele_innov_248_realestate_accept` — 房产中介证据验收
- `kele_innov_249_realestate_communicate` — 房产中介客户沟通
- `kele_innov_250_realestate_deliver` — 房产中介交付打包
- `kele_innov_251_realestate_review` — 房产中介复盘改进
- `kele_innov_252_realestate_risk` — 房产中介风险排查
- `kele_innov_253_realestate_data_review` — 房产中介数据复盘
- `kele_innov_254_realestate_copy` — 房产中介文案优化
- `kele_innov_255_realestate_automation` — 房产中介流程自动化
- `kele_innov_256_realestate_template` — 房产中介模板沉淀
- `kele_innov_257_realestate_case` — 房产中介案例包装
- `kele_innov_258_realestate_followup` — 房产中介跟进提醒
- `kele_innov_259_realestate_cost` — 房产中介成本核算
- `kele_innov_260_realestate_publish` — 房产中介发布清单
### 汽车服务

- `kele_innov_261_auto_clarify` — 汽车服务需求澄清
- `kele_innov_262_auto_spec` — 汽车服务规格编写
- `kele_innov_263_auto_quote` — 汽车服务报价估算
- `kele_innov_264_auto_schedule` — 汽车服务排期计划
- `kele_innov_265_auto_materials` — 汽车服务素材清单
- `kele_innov_266_auto_draft` — 汽车服务初稿生成
- `kele_innov_267_auto_qc` — 汽车服务质量检查
- `kele_innov_268_auto_accept` — 汽车服务证据验收
- `kele_innov_269_auto_communicate` — 汽车服务客户沟通
- `kele_innov_270_auto_deliver` — 汽车服务交付打包
- `kele_innov_271_auto_review` — 汽车服务复盘改进
- `kele_innov_272_auto_risk` — 汽车服务风险排查
- `kele_innov_273_auto_data_review` — 汽车服务数据复盘
- `kele_innov_274_auto_copy` — 汽车服务文案优化
- `kele_innov_275_auto_automation` — 汽车服务流程自动化
- `kele_innov_276_auto_template` — 汽车服务模板沉淀
- `kele_innov_277_auto_case` — 汽车服务案例包装
- `kele_innov_278_auto_followup` — 汽车服务跟进提醒
- `kele_innov_279_auto_cost` — 汽车服务成本核算
- `kele_innov_280_auto_publish` — 汽车服务发布清单
### 教育培训

- `kele_innov_281_education_clarify` — 教育培训需求澄清
- `kele_innov_282_education_spec` — 教育培训规格编写
- `kele_innov_283_education_quote` — 教育培训报价估算
- `kele_innov_284_education_schedule` — 教育培训排期计划
- `kele_innov_285_education_materials` — 教育培训素材清单
- `kele_innov_286_education_draft` — 教育培训初稿生成
- `kele_innov_287_education_qc` — 教育培训质量检查
- `kele_innov_288_education_accept` — 教育培训证据验收
- `kele_innov_289_education_communicate` — 教育培训客户沟通
- `kele_innov_290_education_deliver` — 教育培训交付打包
- `kele_innov_291_education_review` — 教育培训复盘改进
- `kele_innov_292_education_risk` — 教育培训风险排查
- `kele_innov_293_education_data_review` — 教育培训数据复盘
- `kele_innov_294_education_copy` — 教育培训文案优化
- `kele_innov_295_education_automation` — 教育培训流程自动化
- `kele_innov_296_education_template` — 教育培训模板沉淀
- `kele_innov_297_education_case` — 教育培训案例包装
- `kele_innov_298_education_followup` — 教育培训跟进提醒
- `kele_innov_299_education_cost` — 教育培训成本核算
- `kele_innov_300_education_publish` — 教育培训发布清单
### 母婴零售

- `kele_innov_301_baby_clarify` — 母婴零售需求澄清
- `kele_innov_302_baby_spec` — 母婴零售规格编写
- `kele_innov_303_baby_quote` — 母婴零售报价估算
- `kele_innov_304_baby_schedule` — 母婴零售排期计划
- `kele_innov_305_baby_materials` — 母婴零售素材清单
- `kele_innov_306_baby_draft` — 母婴零售初稿生成
- `kele_innov_307_baby_qc` — 母婴零售质量检查
- `kele_innov_308_baby_accept` — 母婴零售证据验收
- `kele_innov_309_baby_communicate` — 母婴零售客户沟通
- `kele_innov_310_baby_deliver` — 母婴零售交付打包
- `kele_innov_311_baby_review` — 母婴零售复盘改进
- `kele_innov_312_baby_risk` — 母婴零售风险排查
- `kele_innov_313_baby_data_review` — 母婴零售数据复盘
- `kele_innov_314_baby_copy` — 母婴零售文案优化
- `kele_innov_315_baby_automation` — 母婴零售流程自动化
- `kele_innov_316_baby_template` — 母婴零售模板沉淀
- `kele_innov_317_baby_case` — 母婴零售案例包装
- `kele_innov_318_baby_followup` — 母婴零售跟进提醒
- `kele_innov_319_baby_cost` — 母婴零售成本核算
- `kele_innov_320_baby_publish` — 母婴零售发布清单
### 宠物服务

- `kele_innov_321_pet_clarify` — 宠物服务需求澄清
- `kele_innov_322_pet_spec` — 宠物服务规格编写
- `kele_innov_323_pet_quote` — 宠物服务报价估算
- `kele_innov_324_pet_schedule` — 宠物服务排期计划
- `kele_innov_325_pet_materials` — 宠物服务素材清单
- `kele_innov_326_pet_draft` — 宠物服务初稿生成
- `kele_innov_327_pet_qc` — 宠物服务质量检查
- `kele_innov_328_pet_accept` — 宠物服务证据验收
- `kele_innov_329_pet_communicate` — 宠物服务客户沟通
- `kele_innov_330_pet_deliver` — 宠物服务交付打包
- `kele_innov_331_pet_review` — 宠物服务复盘改进
- `kele_innov_332_pet_risk` — 宠物服务风险排查
- `kele_innov_333_pet_data_review` — 宠物服务数据复盘
- `kele_innov_334_pet_copy` — 宠物服务文案优化
- `kele_innov_335_pet_automation` — 宠物服务流程自动化
- `kele_innov_336_pet_template` — 宠物服务模板沉淀
- `kele_innov_337_pet_case` — 宠物服务案例包装
- `kele_innov_338_pet_followup` — 宠物服务跟进提醒
- `kele_innov_339_pet_cost` — 宠物服务成本核算
- `kele_innov_340_pet_publish` — 宠物服务发布清单
### 家政保洁

- `kele_innov_341_housekeeping_clarify` — 家政保洁需求澄清
- `kele_innov_342_housekeeping_spec` — 家政保洁规格编写
- `kele_innov_343_housekeeping_quote` — 家政保洁报价估算
- `kele_innov_344_housekeeping_schedule` — 家政保洁排期计划
- `kele_innov_345_housekeeping_materials` — 家政保洁素材清单
- `kele_innov_346_housekeeping_draft` — 家政保洁初稿生成
- `kele_innov_347_housekeeping_qc` — 家政保洁质量检查
- `kele_innov_348_housekeeping_accept` — 家政保洁证据验收
- `kele_innov_349_housekeeping_communicate` — 家政保洁客户沟通
- `kele_innov_350_housekeeping_deliver` — 家政保洁交付打包
- `kele_innov_351_housekeeping_review` — 家政保洁复盘改进
- `kele_innov_352_housekeeping_risk` — 家政保洁风险排查
- `kele_innov_353_housekeeping_data_review` — 家政保洁数据复盘
- `kele_innov_354_housekeeping_copy` — 家政保洁文案优化
- `kele_innov_355_housekeeping_automation` — 家政保洁流程自动化
- `kele_innov_356_housekeeping_template` — 家政保洁模板沉淀
- `kele_innov_357_housekeeping_case` — 家政保洁案例包装
- `kele_innov_358_housekeeping_followup` — 家政保洁跟进提醒
- `kele_innov_359_housekeeping_cost` — 家政保洁成本核算
- `kele_innov_360_housekeeping_publish` — 家政保洁发布清单
### 装修建材

- `kele_innov_361_renovation_clarify` — 装修建材需求澄清
- `kele_innov_362_renovation_spec` — 装修建材规格编写
- `kele_innov_363_renovation_quote` — 装修建材报价估算
- `kele_innov_364_renovation_schedule` — 装修建材排期计划
- `kele_innov_365_renovation_materials` — 装修建材素材清单
- `kele_innov_366_renovation_draft` — 装修建材初稿生成
- `kele_innov_367_renovation_qc` — 装修建材质量检查
- `kele_innov_368_renovation_accept` — 装修建材证据验收
- `kele_innov_369_renovation_communicate` — 装修建材客户沟通
- `kele_innov_370_renovation_deliver` — 装修建材交付打包
- `kele_innov_371_renovation_review` — 装修建材复盘改进
- `kele_innov_372_renovation_risk` — 装修建材风险排查
- `kele_innov_373_renovation_data_review` — 装修建材数据复盘
- `kele_innov_374_renovation_copy` — 装修建材文案优化
- `kele_innov_375_renovation_automation` — 装修建材流程自动化
- `kele_innov_376_renovation_template` — 装修建材模板沉淀
- `kele_innov_377_renovation_case` — 装修建材案例包装
- `kele_innov_378_renovation_followup` — 装修建材跟进提醒
- `kele_innov_379_renovation_cost` — 装修建材成本核算
- `kele_innov_380_renovation_publish` — 装修建材发布清单
### 服装零售

- `kele_innov_381_fashion_clarify` — 服装零售需求澄清
- `kele_innov_382_fashion_spec` — 服装零售规格编写
- `kele_innov_383_fashion_quote` — 服装零售报价估算
- `kele_innov_384_fashion_schedule` — 服装零售排期计划
- `kele_innov_385_fashion_materials` — 服装零售素材清单
- `kele_innov_386_fashion_draft` — 服装零售初稿生成
- `kele_innov_387_fashion_qc` — 服装零售质量检查
- `kele_innov_388_fashion_accept` — 服装零售证据验收
- `kele_innov_389_fashion_communicate` — 服装零售客户沟通
- `kele_innov_390_fashion_deliver` — 服装零售交付打包
- `kele_innov_391_fashion_review` — 服装零售复盘改进
- `kele_innov_392_fashion_risk` — 服装零售风险排查
- `kele_innov_393_fashion_data_review` — 服装零售数据复盘
- `kele_innov_394_fashion_copy` — 服装零售文案优化
- `kele_innov_395_fashion_automation` — 服装零售流程自动化
- `kele_innov_396_fashion_template` — 服装零售模板沉淀
- `kele_innov_397_fashion_case` — 服装零售案例包装
- `kele_innov_398_fashion_followup` — 服装零售跟进提醒
- `kele_innov_399_fashion_cost` — 服装零售成本核算
- `kele_innov_400_fashion_publish` — 服装零售发布清单
### 珠宝饰品

- `kele_innov_401_jewelry_clarify` — 珠宝饰品需求澄清
- `kele_innov_402_jewelry_spec` — 珠宝饰品规格编写
- `kele_innov_403_jewelry_quote` — 珠宝饰品报价估算
- `kele_innov_404_jewelry_schedule` — 珠宝饰品排期计划
- `kele_innov_405_jewelry_materials` — 珠宝饰品素材清单
- `kele_innov_406_jewelry_draft` — 珠宝饰品初稿生成
- `kele_innov_407_jewelry_qc` — 珠宝饰品质量检查
- `kele_innov_408_jewelry_accept` — 珠宝饰品证据验收
- `kele_innov_409_jewelry_communicate` — 珠宝饰品客户沟通
- `kele_innov_410_jewelry_deliver` — 珠宝饰品交付打包
- `kele_innov_411_jewelry_review` — 珠宝饰品复盘改进
- `kele_innov_412_jewelry_risk` — 珠宝饰品风险排查
- `kele_innov_413_jewelry_data_review` — 珠宝饰品数据复盘
- `kele_innov_414_jewelry_copy` — 珠宝饰品文案优化
- `kele_innov_415_jewelry_automation` — 珠宝饰品流程自动化
- `kele_innov_416_jewelry_template` — 珠宝饰品模板沉淀
- `kele_innov_417_jewelry_case` — 珠宝饰品案例包装
- `kele_innov_418_jewelry_followup` — 珠宝饰品跟进提醒
- `kele_innov_419_jewelry_cost` — 珠宝饰品成本核算
- `kele_innov_420_jewelry_publish` — 珠宝饰品发布清单
### 咖啡茶饮

- `kele_innov_421_cafe_clarify` — 咖啡茶饮需求澄清
- `kele_innov_422_cafe_spec` — 咖啡茶饮规格编写
- `kele_innov_423_cafe_quote` — 咖啡茶饮报价估算
- `kele_innov_424_cafe_schedule` — 咖啡茶饮排期计划
- `kele_innov_425_cafe_materials` — 咖啡茶饮素材清单
- `kele_innov_426_cafe_draft` — 咖啡茶饮初稿生成
- `kele_innov_427_cafe_qc` — 咖啡茶饮质量检查
- `kele_innov_428_cafe_accept` — 咖啡茶饮证据验收
- `kele_innov_429_cafe_communicate` — 咖啡茶饮客户沟通
- `kele_innov_430_cafe_deliver` — 咖啡茶饮交付打包
- `kele_innov_431_cafe_review` — 咖啡茶饮复盘改进
- `kele_innov_432_cafe_risk` — 咖啡茶饮风险排查
- `kele_innov_433_cafe_data_review` — 咖啡茶饮数据复盘
- `kele_innov_434_cafe_copy` — 咖啡茶饮文案优化
- `kele_innov_435_cafe_automation` — 咖啡茶饮流程自动化
- `kele_innov_436_cafe_template` — 咖啡茶饮模板沉淀
- `kele_innov_437_cafe_case` — 咖啡茶饮案例包装
- `kele_innov_438_cafe_followup` — 咖啡茶饮跟进提醒
- `kele_innov_439_cafe_cost` — 咖啡茶饮成本核算
- `kele_innov_440_cafe_publish` — 咖啡茶饮发布清单
### 烘焙甜品

- `kele_innov_441_bakery_clarify` — 烘焙甜品需求澄清
- `kele_innov_442_bakery_spec` — 烘焙甜品规格编写
- `kele_innov_443_bakery_quote` — 烘焙甜品报价估算
- `kele_innov_444_bakery_schedule` — 烘焙甜品排期计划
- `kele_innov_445_bakery_materials` — 烘焙甜品素材清单
- `kele_innov_446_bakery_draft` — 烘焙甜品初稿生成
- `kele_innov_447_bakery_qc` — 烘焙甜品质量检查
- `kele_innov_448_bakery_accept` — 烘焙甜品证据验收
- `kele_innov_449_bakery_communicate` — 烘焙甜品客户沟通
- `kele_innov_450_bakery_deliver` — 烘焙甜品交付打包
- `kele_innov_451_bakery_review` — 烘焙甜品复盘改进
- `kele_innov_452_bakery_risk` — 烘焙甜品风险排查
- `kele_innov_453_bakery_data_review` — 烘焙甜品数据复盘
- `kele_innov_454_bakery_copy` — 烘焙甜品文案优化
- `kele_innov_455_bakery_automation` — 烘焙甜品流程自动化
- `kele_innov_456_bakery_template` — 烘焙甜品模板沉淀
- `kele_innov_457_bakery_case` — 烘焙甜品案例包装
- `kele_innov_458_bakery_followup` — 烘焙甜品跟进提醒
- `kele_innov_459_bakery_cost` — 烘焙甜品成本核算
- `kele_innov_460_bakery_publish` — 烘焙甜品发布清单
### 酒店民宿

- `kele_innov_461_hotel_clarify` — 酒店民宿需求澄清
- `kele_innov_462_hotel_spec` — 酒店民宿规格编写
- `kele_innov_463_hotel_quote` — 酒店民宿报价估算
- `kele_innov_464_hotel_schedule` — 酒店民宿排期计划
- `kele_innov_465_hotel_materials` — 酒店民宿素材清单
- `kele_innov_466_hotel_draft` — 酒店民宿初稿生成
- `kele_innov_467_hotel_qc` — 酒店民宿质量检查
- `kele_innov_468_hotel_accept` — 酒店民宿证据验收
- `kele_innov_469_hotel_communicate` — 酒店民宿客户沟通
- `kele_innov_470_hotel_deliver` — 酒店民宿交付打包
- `kele_innov_471_hotel_review` — 酒店民宿复盘改进
- `kele_innov_472_hotel_risk` — 酒店民宿风险排查
- `kele_innov_473_hotel_data_review` — 酒店民宿数据复盘
- `kele_innov_474_hotel_copy` — 酒店民宿文案优化
- `kele_innov_475_hotel_automation` — 酒店民宿流程自动化
- `kele_innov_476_hotel_template` — 酒店民宿模板沉淀
- `kele_innov_477_hotel_case` — 酒店民宿案例包装
- `kele_innov_478_hotel_followup` — 酒店民宿跟进提醒
- `kele_innov_479_hotel_cost` — 酒店民宿成本核算
- `kele_innov_480_hotel_publish` — 酒店民宿发布清单
### 旅游线路

- `kele_innov_481_travel_clarify` — 旅游线路需求澄清
- `kele_innov_482_travel_spec` — 旅游线路规格编写
- `kele_innov_483_travel_quote` — 旅游线路报价估算
- `kele_innov_484_travel_schedule` — 旅游线路排期计划
- `kele_innov_485_travel_materials` — 旅游线路素材清单
- `kele_innov_486_travel_draft` — 旅游线路初稿生成
- `kele_innov_487_travel_qc` — 旅游线路质量检查
- `kele_innov_488_travel_accept` — 旅游线路证据验收
- `kele_innov_489_travel_communicate` — 旅游线路客户沟通
- `kele_innov_490_travel_deliver` — 旅游线路交付打包
- `kele_innov_491_travel_review` — 旅游线路复盘改进
- `kele_innov_492_travel_risk` — 旅游线路风险排查
- `kele_innov_493_travel_data_review` — 旅游线路数据复盘
- `kele_innov_494_travel_copy` — 旅游线路文案优化
- `kele_innov_495_travel_automation` — 旅游线路流程自动化
- `kele_innov_496_travel_template` — 旅游线路模板沉淀
- `kele_innov_497_travel_case` — 旅游线路案例包装
- `kele_innov_498_travel_followup` — 旅游线路跟进提醒
- `kele_innov_499_travel_cost` — 旅游线路成本核算
- `kele_innov_500_travel_publish` — 旅游线路发布清单
### 婚庆策划

- `kele_innov_501_wedding_clarify` — 婚庆策划需求澄清
- `kele_innov_502_wedding_spec` — 婚庆策划规格编写
- `kele_innov_503_wedding_quote` — 婚庆策划报价估算
- `kele_innov_504_wedding_schedule` — 婚庆策划排期计划
- `kele_innov_505_wedding_materials` — 婚庆策划素材清单
- `kele_innov_506_wedding_draft` — 婚庆策划初稿生成
- `kele_innov_507_wedding_qc` — 婚庆策划质量检查
- `kele_innov_508_wedding_accept` — 婚庆策划证据验收
- `kele_innov_509_wedding_communicate` — 婚庆策划客户沟通
- `kele_innov_510_wedding_deliver` — 婚庆策划交付打包
- `kele_innov_511_wedding_review` — 婚庆策划复盘改进
- `kele_innov_512_wedding_risk` — 婚庆策划风险排查
- `kele_innov_513_wedding_data_review` — 婚庆策划数据复盘
- `kele_innov_514_wedding_copy` — 婚庆策划文案优化
- `kele_innov_515_wedding_automation` — 婚庆策划流程自动化
- `kele_innov_516_wedding_template` — 婚庆策划模板沉淀
- `kele_innov_517_wedding_case` — 婚庆策划案例包装
- `kele_innov_518_wedding_followup` — 婚庆策划跟进提醒
- `kele_innov_519_wedding_cost` — 婚庆策划成本核算
- `kele_innov_520_wedding_publish` — 婚庆策划发布清单
### 摄影写真

- `kele_innov_521_photo_clarify` — 摄影写真需求澄清
- `kele_innov_522_photo_spec` — 摄影写真规格编写
- `kele_innov_523_photo_quote` — 摄影写真报价估算
- `kele_innov_524_photo_schedule` — 摄影写真排期计划
- `kele_innov_525_photo_materials` — 摄影写真素材清单
- `kele_innov_526_photo_draft` — 摄影写真初稿生成
- `kele_innov_527_photo_qc` — 摄影写真质量检查
- `kele_innov_528_photo_accept` — 摄影写真证据验收
- `kele_innov_529_photo_communicate` — 摄影写真客户沟通
- `kele_innov_530_photo_deliver` — 摄影写真交付打包
- `kele_innov_531_photo_review` — 摄影写真复盘改进
- `kele_innov_532_photo_risk` — 摄影写真风险排查
- `kele_innov_533_photo_data_review` — 摄影写真数据复盘
- `kele_innov_534_photo_copy` — 摄影写真文案优化
- `kele_innov_535_photo_automation` — 摄影写真流程自动化
- `kele_innov_536_photo_template` — 摄影写真模板沉淀
- `kele_innov_537_photo_case` — 摄影写真案例包装
- `kele_innov_538_photo_followup` — 摄影写真跟进提醒
- `kele_innov_539_photo_cost` — 摄影写真成本核算
- `kele_innov_540_photo_publish` — 摄影写真发布清单
### 律师咨询辅助

- `kele_innov_541_legal_aid_clarify` — 律师咨询辅助需求澄清
- `kele_innov_542_legal_aid_spec` — 律师咨询辅助规格编写
- `kele_innov_543_legal_aid_quote` — 律师咨询辅助报价估算
- `kele_innov_544_legal_aid_schedule` — 律师咨询辅助排期计划
- `kele_innov_545_legal_aid_materials` — 律师咨询辅助素材清单
- `kele_innov_546_legal_aid_draft` — 律师咨询辅助初稿生成
- `kele_innov_547_legal_aid_qc` — 律师咨询辅助质量检查
- `kele_innov_548_legal_aid_accept` — 律师咨询辅助证据验收
- `kele_innov_549_legal_aid_communicate` — 律师咨询辅助客户沟通
- `kele_innov_550_legal_aid_deliver` — 律师咨询辅助交付打包
- `kele_innov_551_legal_aid_review` — 律师咨询辅助复盘改进
- `kele_innov_552_legal_aid_risk` — 律师咨询辅助风险排查
- `kele_innov_553_legal_aid_data_review` — 律师咨询辅助数据复盘
- `kele_innov_554_legal_aid_copy` — 律师咨询辅助文案优化
- `kele_innov_555_legal_aid_automation` — 律师咨询辅助流程自动化
- `kele_innov_556_legal_aid_template` — 律师咨询辅助模板沉淀
- `kele_innov_557_legal_aid_case` — 律师咨询辅助案例包装
- `kele_innov_558_legal_aid_followup` — 律师咨询辅助跟进提醒
- `kele_innov_559_legal_aid_cost` — 律师咨询辅助成本核算
- `kele_innov_560_legal_aid_publish` — 律师咨询辅助发布清单
### 财税记账辅助

- `kele_innov_561_tax_aid_clarify` — 财税记账辅助需求澄清
- `kele_innov_562_tax_aid_spec` — 财税记账辅助规格编写
- `kele_innov_563_tax_aid_quote` — 财税记账辅助报价估算
- `kele_innov_564_tax_aid_schedule` — 财税记账辅助排期计划
- `kele_innov_565_tax_aid_materials` — 财税记账辅助素材清单
- `kele_innov_566_tax_aid_draft` — 财税记账辅助初稿生成
- `kele_innov_567_tax_aid_qc` — 财税记账辅助质量检查
- `kele_innov_568_tax_aid_accept` — 财税记账辅助证据验收
- `kele_innov_569_tax_aid_communicate` — 财税记账辅助客户沟通
- `kele_innov_570_tax_aid_deliver` — 财税记账辅助交付打包
- `kele_innov_571_tax_aid_review` — 财税记账辅助复盘改进
- `kele_innov_572_tax_aid_risk` — 财税记账辅助风险排查
- `kele_innov_573_tax_aid_data_review` — 财税记账辅助数据复盘
- `kele_innov_574_tax_aid_copy` — 财税记账辅助文案优化
- `kele_innov_575_tax_aid_automation` — 财税记账辅助流程自动化
- `kele_innov_576_tax_aid_template` — 财税记账辅助模板沉淀
- `kele_innov_577_tax_aid_case` — 财税记账辅助案例包装
- `kele_innov_578_tax_aid_followup` — 财税记账辅助跟进提醒
- `kele_innov_579_tax_aid_cost` — 财税记账辅助成本核算
- `kele_innov_580_tax_aid_publish` — 财税记账辅助发布清单
### 人力招聘

- `kele_innov_581_recruiting_clarify` — 人力招聘需求澄清
- `kele_innov_582_recruiting_spec` — 人力招聘规格编写
- `kele_innov_583_recruiting_quote` — 人力招聘报价估算
- `kele_innov_584_recruiting_schedule` — 人力招聘排期计划
- `kele_innov_585_recruiting_materials` — 人力招聘素材清单
- `kele_innov_586_recruiting_draft` — 人力招聘初稿生成
- `kele_innov_587_recruiting_qc` — 人力招聘质量检查
- `kele_innov_588_recruiting_accept` — 人力招聘证据验收
- `kele_innov_589_recruiting_communicate` — 人力招聘客户沟通
- `kele_innov_590_recruiting_deliver` — 人力招聘交付打包
- `kele_innov_591_recruiting_review` — 人力招聘复盘改进
- `kele_innov_592_recruiting_risk` — 人力招聘风险排查
- `kele_innov_593_recruiting_data_review` — 人力招聘数据复盘
- `kele_innov_594_recruiting_copy` — 人力招聘文案优化
- `kele_innov_595_recruiting_automation` — 人力招聘流程自动化
- `kele_innov_596_recruiting_template` — 人力招聘模板沉淀
- `kele_innov_597_recruiting_case` — 人力招聘案例包装
- `kele_innov_598_recruiting_followup` — 人力招聘跟进提醒
- `kele_innov_599_recruiting_cost` — 人力招聘成本核算
- `kele_innov_600_recruiting_publish` — 人力招聘发布清单
### 企业培训

- `kele_innov_601_training_clarify` — 企业培训需求澄清
- `kele_innov_602_training_spec` — 企业培训规格编写
- `kele_innov_603_training_quote` — 企业培训报价估算
- `kele_innov_604_training_schedule` — 企业培训排期计划
- `kele_innov_605_training_materials` — 企业培训素材清单
- `kele_innov_606_training_draft` — 企业培训初稿生成
- `kele_innov_607_training_qc` — 企业培训质量检查
- `kele_innov_608_training_accept` — 企业培训证据验收
- `kele_innov_609_training_communicate` — 企业培训客户沟通
- `kele_innov_610_training_deliver` — 企业培训交付打包
- `kele_innov_611_training_review` — 企业培训复盘改进
- `kele_innov_612_training_risk` — 企业培训风险排查
- `kele_innov_613_training_data_review` — 企业培训数据复盘
- `kele_innov_614_training_copy` — 企业培训文案优化
- `kele_innov_615_training_automation` — 企业培训流程自动化
- `kele_innov_616_training_template` — 企业培训模板沉淀
- `kele_innov_617_training_case` — 企业培训案例包装
- `kele_innov_618_training_followup` — 企业培训跟进提醒
- `kele_innov_619_training_cost` — 企业培训成本核算
- `kele_innov_620_training_publish` — 企业培训发布清单
### 电商运营

- `kele_innov_621_ecommerce_clarify` — 电商运营需求澄清
- `kele_innov_622_ecommerce_spec` — 电商运营规格编写
- `kele_innov_623_ecommerce_quote` — 电商运营报价估算
- `kele_innov_624_ecommerce_schedule` — 电商运营排期计划
- `kele_innov_625_ecommerce_materials` — 电商运营素材清单
- `kele_innov_626_ecommerce_draft` — 电商运营初稿生成
- `kele_innov_627_ecommerce_qc` — 电商运营质量检查
- `kele_innov_628_ecommerce_accept` — 电商运营证据验收
- `kele_innov_629_ecommerce_communicate` — 电商运营客户沟通
- `kele_innov_630_ecommerce_deliver` — 电商运营交付打包
- `kele_innov_631_ecommerce_review` — 电商运营复盘改进
- `kele_innov_632_ecommerce_risk` — 电商运营风险排查
- `kele_innov_633_ecommerce_data_review` — 电商运营数据复盘
- `kele_innov_634_ecommerce_copy` — 电商运营文案优化
- `kele_innov_635_ecommerce_automation` — 电商运营流程自动化
- `kele_innov_636_ecommerce_template` — 电商运营模板沉淀
- `kele_innov_637_ecommerce_case` — 电商运营案例包装
- `kele_innov_638_ecommerce_followup` — 电商运营跟进提醒
- `kele_innov_639_ecommerce_cost` — 电商运营成本核算
- `kele_innov_640_ecommerce_publish` — 电商运营发布清单
### 直播带货

- `kele_innov_641_livestream_clarify` — 直播带货需求澄清
- `kele_innov_642_livestream_spec` — 直播带货规格编写
- `kele_innov_643_livestream_quote` — 直播带货报价估算
- `kele_innov_644_livestream_schedule` — 直播带货排期计划
- `kele_innov_645_livestream_materials` — 直播带货素材清单
- `kele_innov_646_livestream_draft` — 直播带货初稿生成
- `kele_innov_647_livestream_qc` — 直播带货质量检查
- `kele_innov_648_livestream_accept` — 直播带货证据验收
- `kele_innov_649_livestream_communicate` — 直播带货客户沟通
- `kele_innov_650_livestream_deliver` — 直播带货交付打包
- `kele_innov_651_livestream_review` — 直播带货复盘改进
- `kele_innov_652_livestream_risk` — 直播带货风险排查
- `kele_innov_653_livestream_data_review` — 直播带货数据复盘
- `kele_innov_654_livestream_copy` — 直播带货文案优化
- `kele_innov_655_livestream_automation` — 直播带货流程自动化
- `kele_innov_656_livestream_template` — 直播带货模板沉淀
- `kele_innov_657_livestream_case` — 直播带货案例包装
- `kele_innov_658_livestream_followup` — 直播带货跟进提醒
- `kele_innov_659_livestream_cost` — 直播带货成本核算
- `kele_innov_660_livestream_publish` — 直播带货发布清单
### 短视频代运营

- `kele_innov_661_shortvideo_clarify` — 短视频代运营需求澄清
- `kele_innov_662_shortvideo_spec` — 短视频代运营规格编写
- `kele_innov_663_shortvideo_quote` — 短视频代运营报价估算
- `kele_innov_664_shortvideo_schedule` — 短视频代运营排期计划
- `kele_innov_665_shortvideo_materials` — 短视频代运营素材清单
- `kele_innov_666_shortvideo_draft` — 短视频代运营初稿生成
- `kele_innov_667_shortvideo_qc` — 短视频代运营质量检查
- `kele_innov_668_shortvideo_accept` — 短视频代运营证据验收
- `kele_innov_669_shortvideo_communicate` — 短视频代运营客户沟通
- `kele_innov_670_shortvideo_deliver` — 短视频代运营交付打包
- `kele_innov_671_shortvideo_review` — 短视频代运营复盘改进
- `kele_innov_672_shortvideo_risk` — 短视频代运营风险排查
- `kele_innov_673_shortvideo_data_review` — 短视频代运营数据复盘
- `kele_innov_674_shortvideo_copy` — 短视频代运营文案优化
- `kele_innov_675_shortvideo_automation` — 短视频代运营流程自动化
- `kele_innov_676_shortvideo_template` — 短视频代运营模板沉淀
- `kele_innov_677_shortvideo_case` — 短视频代运营案例包装
- `kele_innov_678_shortvideo_followup` — 短视频代运营跟进提醒
- `kele_innov_679_shortvideo_cost` — 短视频代运营成本核算
- `kele_innov_680_shortvideo_publish` — 短视频代运营发布清单
### 品牌设计

- `kele_innov_681_brand_clarify` — 品牌设计需求澄清
- `kele_innov_682_brand_spec` — 品牌设计规格编写
- `kele_innov_683_brand_quote` — 品牌设计报价估算
- `kele_innov_684_brand_schedule` — 品牌设计排期计划
- `kele_innov_685_brand_materials` — 品牌设计素材清单
- `kele_innov_686_brand_draft` — 品牌设计初稿生成
- `kele_innov_687_brand_qc` — 品牌设计质量检查
- `kele_innov_688_brand_accept` — 品牌设计证据验收
- `kele_innov_689_brand_communicate` — 品牌设计客户沟通
- `kele_innov_690_brand_deliver` — 品牌设计交付打包
- `kele_innov_691_brand_review` — 品牌设计复盘改进
- `kele_innov_692_brand_risk` — 品牌设计风险排查
- `kele_innov_693_brand_data_review` — 品牌设计数据复盘
- `kele_innov_694_brand_copy` — 品牌设计文案优化
- `kele_innov_695_brand_automation` — 品牌设计流程自动化
- `kele_innov_696_brand_template` — 品牌设计模板沉淀
- `kele_innov_697_brand_case` — 品牌设计案例包装
- `kele_innov_698_brand_followup` — 品牌设计跟进提醒
- `kele_innov_699_brand_cost` — 品牌设计成本核算
- `kele_innov_700_brand_publish` — 品牌设计发布清单
### 包装设计

- `kele_innov_701_packaging_clarify` — 包装设计需求澄清
- `kele_innov_702_packaging_spec` — 包装设计规格编写
- `kele_innov_703_packaging_quote` — 包装设计报价估算
- `kele_innov_704_packaging_schedule` — 包装设计排期计划
- `kele_innov_705_packaging_materials` — 包装设计素材清单
- `kele_innov_706_packaging_draft` — 包装设计初稿生成
- `kele_innov_707_packaging_qc` — 包装设计质量检查
- `kele_innov_708_packaging_accept` — 包装设计证据验收
- `kele_innov_709_packaging_communicate` — 包装设计客户沟通
- `kele_innov_710_packaging_deliver` — 包装设计交付打包
- `kele_innov_711_packaging_review` — 包装设计复盘改进
- `kele_innov_712_packaging_risk` — 包装设计风险排查
- `kele_innov_713_packaging_data_review` — 包装设计数据复盘
- `kele_innov_714_packaging_copy` — 包装设计文案优化
- `kele_innov_715_packaging_automation` — 包装设计流程自动化
- `kele_innov_716_packaging_template` — 包装设计模板沉淀
- `kele_innov_717_packaging_case` — 包装设计案例包装
- `kele_innov_718_packaging_followup` — 包装设计跟进提醒
- `kele_innov_719_packaging_cost` — 包装设计成本核算
- `kele_innov_720_packaging_publish` — 包装设计发布清单
### PPT汇报

- `kele_innov_721_ppt_clarify` — PPT汇报需求澄清
- `kele_innov_722_ppt_spec` — PPT汇报规格编写
- `kele_innov_723_ppt_quote` — PPT汇报报价估算
- `kele_innov_724_ppt_schedule` — PPT汇报排期计划
- `kele_innov_725_ppt_materials` — PPT汇报素材清单
- `kele_innov_726_ppt_draft` — PPT汇报初稿生成
- `kele_innov_727_ppt_qc` — PPT汇报质量检查
- `kele_innov_728_ppt_accept` — PPT汇报证据验收
- `kele_innov_729_ppt_communicate` — PPT汇报客户沟通
- `kele_innov_730_ppt_deliver` — PPT汇报交付打包
- `kele_innov_731_ppt_review` — PPT汇报复盘改进
- `kele_innov_732_ppt_risk` — PPT汇报风险排查
- `kele_innov_733_ppt_data_review` — PPT汇报数据复盘
- `kele_innov_734_ppt_copy` — PPT汇报文案优化
- `kele_innov_735_ppt_automation` — PPT汇报流程自动化
- `kele_innov_736_ppt_template` — PPT汇报模板沉淀
- `kele_innov_737_ppt_case` — PPT汇报案例包装
- `kele_innov_738_ppt_followup` — PPT汇报跟进提醒
- `kele_innov_739_ppt_cost` — PPT汇报成本核算
- `kele_innov_740_ppt_publish` — PPT汇报发布清单
### 简历求职

- `kele_innov_741_jobhunt_clarify` — 简历求职需求澄清
- `kele_innov_742_jobhunt_spec` — 简历求职规格编写
- `kele_innov_743_jobhunt_quote` — 简历求职报价估算
- `kele_innov_744_jobhunt_schedule` — 简历求职排期计划
- `kele_innov_745_jobhunt_materials` — 简历求职素材清单
- `kele_innov_746_jobhunt_draft` — 简历求职初稿生成
- `kele_innov_747_jobhunt_qc` — 简历求职质量检查
- `kele_innov_748_jobhunt_accept` — 简历求职证据验收
- `kele_innov_749_jobhunt_communicate` — 简历求职客户沟通
- `kele_innov_750_jobhunt_deliver` — 简历求职交付打包
- `kele_innov_751_jobhunt_review` — 简历求职复盘改进
- `kele_innov_752_jobhunt_risk` — 简历求职风险排查
- `kele_innov_753_jobhunt_data_review` — 简历求职数据复盘
- `kele_innov_754_jobhunt_copy` — 简历求职文案优化
- `kele_innov_755_jobhunt_automation` — 简历求职流程自动化
- `kele_innov_756_jobhunt_template` — 简历求职模板沉淀
- `kele_innov_757_jobhunt_case` — 简历求职案例包装
- `kele_innov_758_jobhunt_followup` — 简历求职跟进提醒
- `kele_innov_759_jobhunt_cost` — 简历求职成本核算
- `kele_innov_760_jobhunt_publish` — 简历求职发布清单
### AI客服

- `kele_innov_761_ai_service_clarify` — AI客服需求澄清
- `kele_innov_762_ai_service_spec` — AI客服规格编写
- `kele_innov_763_ai_service_quote` — AI客服报价估算
- `kele_innov_764_ai_service_schedule` — AI客服排期计划
- `kele_innov_765_ai_service_materials` — AI客服素材清单
- `kele_innov_766_ai_service_draft` — AI客服初稿生成
- `kele_innov_767_ai_service_qc` — AI客服质量检查
- `kele_innov_768_ai_service_accept` — AI客服证据验收
- `kele_innov_769_ai_service_communicate` — AI客服客户沟通
- `kele_innov_770_ai_service_deliver` — AI客服交付打包
- `kele_innov_771_ai_service_review` — AI客服复盘改进
- `kele_innov_772_ai_service_risk` — AI客服风险排查
- `kele_innov_773_ai_service_data_review` — AI客服数据复盘
- `kele_innov_774_ai_service_copy` — AI客服文案优化
- `kele_innov_775_ai_service_automation` — AI客服流程自动化
- `kele_innov_776_ai_service_template` — AI客服模板沉淀
- `kele_innov_777_ai_service_case` — AI客服案例包装
- `kele_innov_778_ai_service_followup` — AI客服跟进提醒
- `kele_innov_779_ai_service_cost` — AI客服成本核算
- `kele_innov_780_ai_service_publish` — AI客服发布清单
### 知识库问答

- `kele_innov_781_knowledge_clarify` — 知识库问答需求澄清
- `kele_innov_782_knowledge_spec` — 知识库问答规格编写
- `kele_innov_783_knowledge_quote` — 知识库问答报价估算
- `kele_innov_784_knowledge_schedule` — 知识库问答排期计划
- `kele_innov_785_knowledge_materials` — 知识库问答素材清单
- `kele_innov_786_knowledge_draft` — 知识库问答初稿生成
- `kele_innov_787_knowledge_qc` — 知识库问答质量检查
- `kele_innov_788_knowledge_accept` — 知识库问答证据验收
- `kele_innov_789_knowledge_communicate` — 知识库问答客户沟通
- `kele_innov_790_knowledge_deliver` — 知识库问答交付打包
- `kele_innov_791_knowledge_review` — 知识库问答复盘改进
- `kele_innov_792_knowledge_risk` — 知识库问答风险排查
- `kele_innov_793_knowledge_data_review` — 知识库问答数据复盘
- `kele_innov_794_knowledge_copy` — 知识库问答文案优化
- `kele_innov_795_knowledge_automation` — 知识库问答流程自动化
- `kele_innov_796_knowledge_template` — 知识库问答模板沉淀
- `kele_innov_797_knowledge_case` — 知识库问答案例包装
- `kele_innov_798_knowledge_followup` — 知识库问答跟进提醒
- `kele_innov_799_knowledge_cost` — 知识库问答成本核算
- `kele_innov_800_knowledge_publish` — 知识库问答发布清单
### 数据报表

- `kele_innov_801_data_report_clarify` — 数据报表需求澄清
- `kele_innov_802_data_report_spec` — 数据报表规格编写
- `kele_innov_803_data_report_quote` — 数据报表报价估算
- `kele_innov_804_data_report_schedule` — 数据报表排期计划
- `kele_innov_805_data_report_materials` — 数据报表素材清单
- `kele_innov_806_data_report_draft` — 数据报表初稿生成
- `kele_innov_807_data_report_qc` — 数据报表质量检查
- `kele_innov_808_data_report_accept` — 数据报表证据验收
- `kele_innov_809_data_report_communicate` — 数据报表客户沟通
- `kele_innov_810_data_report_deliver` — 数据报表交付打包
- `kele_innov_811_data_report_review` — 数据报表复盘改进
- `kele_innov_812_data_report_risk` — 数据报表风险排查
- `kele_innov_813_data_report_data_review` — 数据报表数据复盘
- `kele_innov_814_data_report_copy` — 数据报表文案优化
- `kele_innov_815_data_report_automation` — 数据报表流程自动化
- `kele_innov_816_data_report_template` — 数据报表模板沉淀
- `kele_innov_817_data_report_case` — 数据报表案例包装
- `kele_innov_818_data_report_followup` — 数据报表跟进提醒
- `kele_innov_819_data_report_cost` — 数据报表成本核算
- `kele_innov_820_data_report_publish` — 数据报表发布清单
### 会议纪要

- `kele_innov_821_meeting_clarify` — 会议纪要需求澄清
- `kele_innov_822_meeting_spec` — 会议纪要规格编写
- `kele_innov_823_meeting_quote` — 会议纪要报价估算
- `kele_innov_824_meeting_schedule` — 会议纪要排期计划
- `kele_innov_825_meeting_materials` — 会议纪要素材清单
- `kele_innov_826_meeting_draft` — 会议纪要初稿生成
- `kele_innov_827_meeting_qc` — 会议纪要质量检查
- `kele_innov_828_meeting_accept` — 会议纪要证据验收
- `kele_innov_829_meeting_communicate` — 会议纪要客户沟通
- `kele_innov_830_meeting_deliver` — 会议纪要交付打包
- `kele_innov_831_meeting_review` — 会议纪要复盘改进
- `kele_innov_832_meeting_risk` — 会议纪要风险排查
- `kele_innov_833_meeting_data_review` — 会议纪要数据复盘
- `kele_innov_834_meeting_copy` — 会议纪要文案优化
- `kele_innov_835_meeting_automation` — 会议纪要流程自动化
- `kele_innov_836_meeting_template` — 会议纪要模板沉淀
- `kele_innov_837_meeting_case` — 会议纪要案例包装
- `kele_innov_838_meeting_followup` — 会议纪要跟进提醒
- `kele_innov_839_meeting_cost` — 会议纪要成本核算
- `kele_innov_840_meeting_publish` — 会议纪要发布清单
### 新闻简报

- `kele_innov_841_news_clarify` — 新闻简报需求澄清
- `kele_innov_842_news_spec` — 新闻简报规格编写
- `kele_innov_843_news_quote` — 新闻简报报价估算
- `kele_innov_844_news_schedule` — 新闻简报排期计划
- `kele_innov_845_news_materials` — 新闻简报素材清单
- `kele_innov_846_news_draft` — 新闻简报初稿生成
- `kele_innov_847_news_qc` — 新闻简报质量检查
- `kele_innov_848_news_accept` — 新闻简报证据验收
- `kele_innov_849_news_communicate` — 新闻简报客户沟通
- `kele_innov_850_news_deliver` — 新闻简报交付打包
- `kele_innov_851_news_review` — 新闻简报复盘改进
- `kele_innov_852_news_risk` — 新闻简报风险排查
- `kele_innov_853_news_data_review` — 新闻简报数据复盘
- `kele_innov_854_news_copy` — 新闻简报文案优化
- `kele_innov_855_news_automation` — 新闻简报流程自动化
- `kele_innov_856_news_template` — 新闻简报模板沉淀
- `kele_innov_857_news_case` — 新闻简报案例包装
- `kele_innov_858_news_followup` — 新闻简报跟进提醒
- `kele_innov_859_news_cost` — 新闻简报成本核算
- `kele_innov_860_news_publish` — 新闻简报发布清单
### 活动策划

- `kele_innov_861_event_clarify` — 活动策划需求澄清
- `kele_innov_862_event_spec` — 活动策划规格编写
- `kele_innov_863_event_quote` — 活动策划报价估算
- `kele_innov_864_event_schedule` — 活动策划排期计划
- `kele_innov_865_event_materials` — 活动策划素材清单
- `kele_innov_866_event_draft` — 活动策划初稿生成
- `kele_innov_867_event_qc` — 活动策划质量检查
- `kele_innov_868_event_accept` — 活动策划证据验收
- `kele_innov_869_event_communicate` — 活动策划客户沟通
- `kele_innov_870_event_deliver` — 活动策划交付打包
- `kele_innov_871_event_review` — 活动策划复盘改进
- `kele_innov_872_event_risk` — 活动策划风险排查
- `kele_innov_873_event_data_review` — 活动策划数据复盘
- `kele_innov_874_event_copy` — 活动策划文案优化
- `kele_innov_875_event_automation` — 活动策划流程自动化
- `kele_innov_876_event_template` — 活动策划模板沉淀
- `kele_innov_877_event_case` — 活动策划案例包装
- `kele_innov_878_event_followup` — 活动策划跟进提醒
- `kele_innov_879_event_cost` — 活动策划成本核算
- `kele_innov_880_event_publish` — 活动策划发布清单
### 社群运营

- `kele_innov_881_community_clarify` — 社群运营需求澄清
- `kele_innov_882_community_spec` — 社群运营规格编写
- `kele_innov_883_community_quote` — 社群运营报价估算
- `kele_innov_884_community_schedule` — 社群运营排期计划
- `kele_innov_885_community_materials` — 社群运营素材清单
- `kele_innov_886_community_draft` — 社群运营初稿生成
- `kele_innov_887_community_qc` — 社群运营质量检查
- `kele_innov_888_community_accept` — 社群运营证据验收
- `kele_innov_889_community_communicate` — 社群运营客户沟通
- `kele_innov_890_community_deliver` — 社群运营交付打包
- `kele_innov_891_community_review` — 社群运营复盘改进
- `kele_innov_892_community_risk` — 社群运营风险排查
- `kele_innov_893_community_data_review` — 社群运营数据复盘
- `kele_innov_894_community_copy` — 社群运营文案优化
- `kele_innov_895_community_automation` — 社群运营流程自动化
- `kele_innov_896_community_template` — 社群运营模板沉淀
- `kele_innov_897_community_case` — 社群运营案例包装
- `kele_innov_898_community_followup` — 社群运营跟进提醒
- `kele_innov_899_community_cost` — 社群运营成本核算
- `kele_innov_900_community_publish` — 社群运营发布清单
### 私域转化

- `kele_innov_901_private_domain_clarify` — 私域转化需求澄清
- `kele_innov_902_private_domain_spec` — 私域转化规格编写
- `kele_innov_903_private_domain_quote` — 私域转化报价估算
- `kele_innov_904_private_domain_schedule` — 私域转化排期计划
- `kele_innov_905_private_domain_materials` — 私域转化素材清单
- `kele_innov_906_private_domain_draft` — 私域转化初稿生成
- `kele_innov_907_private_domain_qc` — 私域转化质量检查
- `kele_innov_908_private_domain_accept` — 私域转化证据验收
- `kele_innov_909_private_domain_communicate` — 私域转化客户沟通
- `kele_innov_910_private_domain_deliver` — 私域转化交付打包
- `kele_innov_911_private_domain_review` — 私域转化复盘改进
- `kele_innov_912_private_domain_risk` — 私域转化风险排查
- `kele_innov_913_private_domain_data_review` — 私域转化数据复盘
- `kele_innov_914_private_domain_copy` — 私域转化文案优化
- `kele_innov_915_private_domain_automation` — 私域转化流程自动化
- `kele_innov_916_private_domain_template` — 私域转化模板沉淀
- `kele_innov_917_private_domain_case` — 私域转化案例包装
- `kele_innov_918_private_domain_followup` — 私域转化跟进提醒
- `kele_innov_919_private_domain_cost` — 私域转化成本核算
- `kele_innov_920_private_domain_publish` — 私域转化发布清单
### 技能上架

- `kele_innov_921_skill_store_clarify` — 技能上架需求澄清
- `kele_innov_922_skill_store_spec` — 技能上架规格编写
- `kele_innov_923_skill_store_quote` — 技能上架报价估算
- `kele_innov_924_skill_store_schedule` — 技能上架排期计划
- `kele_innov_925_skill_store_materials` — 技能上架素材清单
- `kele_innov_926_skill_store_draft` — 技能上架初稿生成
- `kele_innov_927_skill_store_qc` — 技能上架质量检查
- `kele_innov_928_skill_store_accept` — 技能上架证据验收
- `kele_innov_929_skill_store_communicate` — 技能上架客户沟通
- `kele_innov_930_skill_store_deliver` — 技能上架交付打包
- `kele_innov_931_skill_store_review` — 技能上架复盘改进
- `kele_innov_932_skill_store_risk` — 技能上架风险排查
- `kele_innov_933_skill_store_data_review` — 技能上架数据复盘
- `kele_innov_934_skill_store_copy` — 技能上架文案优化
- `kele_innov_935_skill_store_automation` — 技能上架流程自动化
- `kele_innov_936_skill_store_template` — 技能上架模板沉淀
- `kele_innov_937_skill_store_case` — 技能上架案例包装
- `kele_innov_938_skill_store_followup` — 技能上架跟进提醒
- `kele_innov_939_skill_store_cost` — 技能上架成本核算
- `kele_innov_940_skill_store_publish` — 技能上架发布清单
### 模型路由

- `kele_innov_941_model_routing_clarify` — 模型路由需求澄清
- `kele_innov_942_model_routing_spec` — 模型路由规格编写
- `kele_innov_943_model_routing_quote` — 模型路由报价估算
- `kele_innov_944_model_routing_schedule` — 模型路由排期计划
- `kele_innov_945_model_routing_materials` — 模型路由素材清单
- `kele_innov_946_model_routing_draft` — 模型路由初稿生成
- `kele_innov_947_model_routing_qc` — 模型路由质量检查
- `kele_innov_948_model_routing_accept` — 模型路由证据验收
- `kele_innov_949_model_routing_communicate` — 模型路由客户沟通
- `kele_innov_950_model_routing_deliver` — 模型路由交付打包
- `kele_innov_951_model_routing_review` — 模型路由复盘改进
- `kele_innov_952_model_routing_risk` — 模型路由风险排查
- `kele_innov_953_model_routing_data_review` — 模型路由数据复盘
- `kele_innov_954_model_routing_copy` — 模型路由文案优化
- `kele_innov_955_model_routing_automation` — 模型路由流程自动化
- `kele_innov_956_model_routing_template` — 模型路由模板沉淀
- `kele_innov_957_model_routing_case` — 模型路由案例包装
- `kele_innov_958_model_routing_followup` — 模型路由跟进提醒
- `kele_innov_959_model_routing_cost` — 模型路由成本核算
- `kele_innov_960_model_routing_publish` — 模型路由发布清单
### 免费额度

- `kele_innov_961_free_quota_clarify` — 免费额度需求澄清
- `kele_innov_962_free_quota_spec` — 免费额度规格编写
- `kele_innov_963_free_quota_quote` — 免费额度报价估算
- `kele_innov_964_free_quota_schedule` — 免费额度排期计划
- `kele_innov_965_free_quota_materials` — 免费额度素材清单
- `kele_innov_966_free_quota_draft` — 免费额度初稿生成
- `kele_innov_967_free_quota_qc` — 免费额度质量检查
- `kele_innov_968_free_quota_accept` — 免费额度证据验收
- `kele_innov_969_free_quota_communicate` — 免费额度客户沟通
- `kele_innov_970_free_quota_deliver` — 免费额度交付打包
- `kele_innov_971_free_quota_review` — 免费额度复盘改进
- `kele_innov_972_free_quota_risk` — 免费额度风险排查
- `kele_innov_973_free_quota_data_review` — 免费额度数据复盘
- `kele_innov_974_free_quota_copy` — 免费额度文案优化
- `kele_innov_975_free_quota_automation` — 免费额度流程自动化
- `kele_innov_976_free_quota_template` — 免费额度模板沉淀
- `kele_innov_977_free_quota_case` — 免费额度案例包装
- `kele_innov_978_free_quota_followup` — 免费额度跟进提醒
- `kele_innov_979_free_quota_cost` — 免费额度成本核算
- `kele_innov_980_free_quota_publish` — 免费额度发布清单
### 安全合规

- `kele_innov_981_security_clarify` — 安全合规需求澄清
- `kele_innov_982_security_spec` — 安全合规规格编写
- `kele_innov_983_security_quote` — 安全合规报价估算
- `kele_innov_984_security_schedule` — 安全合规排期计划
- `kele_innov_985_security_materials` — 安全合规素材清单
- `kele_innov_986_security_draft` — 安全合规初稿生成
- `kele_innov_987_security_qc` — 安全合规质量检查
- `kele_innov_988_security_accept` — 安全合规证据验收
- `kele_innov_989_security_communicate` — 安全合规客户沟通
- `kele_innov_990_security_deliver` — 安全合规交付打包
- `kele_innov_991_security_review` — 安全合规复盘改进
- `kele_innov_992_security_risk` — 安全合规风险排查
- `kele_innov_993_security_data_review` — 安全合规数据复盘
- `kele_innov_994_security_copy` — 安全合规文案优化
- `kele_innov_995_security_automation` — 安全合规流程自动化
- `kele_innov_996_security_template` — 安全合规模板沉淀
- `kele_innov_997_security_case` — 安全合规案例包装
- `kele_innov_998_security_followup` — 安全合规跟进提醒
- `kele_innov_999_security_cost` — 安全合规成本核算
- `kele_innov_1000_security_publish` — 安全合规发布清单

## 检查
```bash
python3 check_all.py
python3 skills/<技能目录>/selftest.py
```
