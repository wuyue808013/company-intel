# Changelog

## v2.5.0 (2026-12-25)

**多国本地化**：从「美/英为主」扩展到日本、韩国、俄罗斯、法国、德国（Tier 1 完整支持，含本地语言模板），并把「必须用当地可靠来源、拿不到必须说明」写成硬规则。

- 新增 `references/countries.md`：Tier 1 七国（日/韩/俄/法/德/英/美）的本地官方登记处、交易所披露、当地招聘平台、当地员工评价站、字段口径、本地红旗、当地语言检索词；Tier 2 国家/地区速查表；**来源分级 L1–L4**；**当地来源拿不到时的降级协议**（写明原因 + 置信度不得标「高」+ 真实性最高 C）。
- 新增 5 个本地语言模板：`template-ja.md`（日语）、`template-ko.md`（韩语）、`template-fr.md`（法语）、`template-ru.md`（俄语）、`template-de.md`（德语），结构与中/英模板一致，均内嵌「本地权威来源」核查区块。
- `template-en.md`：新增 `Local Sources Check` 区块与「本地来源优先」硬规则。
- `SKILL.md`：原则 9 改为三档语言规则（跟随提问语言 / 当地语言全文 / 当地语言速览）；原则 10 扩为各国口径；新增原则 11（必须用当地可靠来源 + 当地语言重搜 + 降级协议）；Step 1/2/3/7/8/9/11 与输出模板、Resources 同步。
- `references/credibility.md`：新增第六节「各国口径与本地红旗」（日/韩/俄/法/德/英/美 的资本、人员、法人代表、注册号口径与本地红旗）。
- `references/job-search.md` / `job-discovery.md` / `data-sources-global.md`：补当地招聘平台、当地语言检索式与本地化真实性初筛。
- `scripts/scorecard.py`：支持 **7 种语言自动识别**（中/英/日/韩/法/俄/德），新增「本地权威来源核查」检查项（21 项），章节识别改为按 `## ` 标题匹配。
- 新增 `examples/sample_ja_company.md`（日文 A 级样例，虚构公司）；三份中文/英文样例补本地来源核查区块，全部 100/100。
- `README.md` / `references/quickstart-nocode.md`：支持国家与语言说明、当地语言提问示例、Tier 2 无模板的诚实边界。

## v2.4.0 (2026-12-25)

**国际化**：从「只查中国公司」升级为「中国 + 海外公司都能查」，英文提问出英文报告。

- 新增 `references/data-sources-global.md`：美国（州注册处 / SEC EDGAR / OpenCorporates）、英国（Companies House）、欧盟/加/澳/新/中国香港等注册信息、司法监管、融资、股权、高管、岗位、面试、待遇、诈骗信号与英文检索式。
- 新增 `references/template-en.md`：英文报告固定模板（字段与中文章节一一对应）。
- `SKILL.md`：新增原则 9（语言跟随用户 + 按地区选数据源）、原则 10（海外字段不硬套中国口径：注册资本/参保人数/法定代表人 → entity type + authorized shares / headcount / CEO）；Step 1 增「判地区」；Step 2–9 补海外数据源与口径；Resources 增两个新文件。
- `references/credibility.md` 新增第五节「海外公司口径适配」：同一张 100 分评分表换成海外取数口径（headcount、注册处 status、法院/监管记录、Glassdoor/Reddit 舆情），美国注册代理地址不单独当红旗，并补海外红旗（无薪实习、ghost job、培训费、H-1B 虚假承诺、1099 误分类）。
- `references/job-search.md` / `job-discovery.md`：补海外渠道（careers 页 / LinkedIn / Indeed / Glassdoor / Handshake / Wellfound / YC）与海外门槛（work authorization / visa sponsorship / degree / years）。
- `scripts/scorecard.py`：支持中/英文报告自动识别与 20 项同等检查（英文报告也能 0–100 打分）。
- 新增 `examples/sample_en_company.md`（英文 A 级样例，虚构公司）；README 增加 English 章节与目录结构更新。
- `references/quickstart-nocode.md`：补英文提问与海外公司示例。

## v2.3.0 (2026-12-24)

新增**模式 B：反向找岗**（不知道投哪家公司时用）：

- 输入「技能 / 专业 + 城市」，输出按 **大型 / 中型 / 小型** 分层的在招公司清单，不需要先有公司名。
- 每家公司先过 **真实性初筛 5 项**（工商可查 / 参保人数 / 招聘主体一致 / 司法失信 / 舆情红线），皮包、外包、收费实习、培训贷公司**剔除到「避坑区」**，不混进推荐清单。
- 每家给：工商全称、规模（参保/平台口径）、真实性（A/B/C + 依据）、在招岗位（含来源与发布时间）、匹配点、缺口。
- 新增 `references/job-discovery.md`（流程 + 输出模板 + 模式 B 自检清单）；`SKILL.md` 增加「模式选择」与 B1–B5 步骤；README、零代码提问模板同步。
- 说明：`scorecard.py` 仍只校验单公司报告（模式 A），模式 B 按自检清单人工核对。

## v2.2.0 (2026-12-24)

基于首次真实测试（大疆 · 嵌入式实习，A 级 97 分）输出复盘：

- 新增「来源可核对 + 防幻觉」硬规则：URL、岗位编号/申请码、帖子 ID、具体数字必须来自检索原文，写不出就写「站名 + 标题」；日期统一 `YYYY-MM-DD`；没有发布日期的写「未标注发布时间（检索日 YYYY-MM-DD 在招）」。
- 岗位模块补齐：校招/实习/社招三类不得整类省略；每岗必须有「发布时间」+「门槛判断」；面向学生时社招给 1–2 条代表岗并标注不适合。
- 面试题：「通用题」至少 3 条（样本少也要给）。
- 真实性评分表：每行「观察」必须带来源，没有来源的数字不写。
- 隐私：报告不写用户真名，只写「用户背景（年级/目标岗位）」。
- `scorecard.py` 新增 3 项检查（发布时间 / 门槛判断 / 通用题）；修正 A 级样例总分标注不一致。

## v2.1.0 (2026-12-23)

- 新增「零代码版」使用路径：不会 Python、不装环境也能完整使用（README 新增章节 + `references/quickstart-nocode.md`）。
- SKILL.md 自检步骤改为双路径：能跑脚本就 `scorecard.py`，不能跑就用「人工自检清单」；明确「不能因跑不了脚本就跳过自检」。
- 新增对非技术用户的表达要求：大白话、专业词加括号解释。
- 明确 `scripts/` 全部为可选增强，并补充文科/非技术岗同样适用的说明。

## v2.0.0 (2026-12-23)

首个公开版本。相对内部 v1 的升级：

- 新增 **真实性核验与置信度评级**：6 维度 100 分评分表 + A/B/C/D 四级结论 + 30 项红旗清单（`references/credibility.md`）。
- 新增 **岗位查找规则**：校招/实习/社招分类、门槛判断（年级/学历/院校）、假岗位与收费陷阱识别（`references/job-search.md`）。
- 新增 **简历匹配（可选模块）**：关键词命中率、只重排不编造、ATS 友好格式（`references/resume-match.md`）。
- 新增脚本：`scripts/scorecard.py`（报告自检）、`scripts/gap.py`（JD 命中率）、`scripts/render.py`（转 HTML/PDF）。
- 新增 `examples/`：A 级与 D 级两份样例报告。
- 输出模板顶部固定「真实性结论 + 置信度 + 一句话结论」。
- 数据源表补齐真实性核验来源（裁判文书、失信被执行、黑猫投诉、经营异常等）。
- 中英双语触发词。

## v1.0.0 (2026-12-22)

- 初版：工商信息、融资轮次、股权关系、高管、在招岗位、面试题、上班制度、福利。
