# company-intel

**一句话**：输入一个公司名，返回一份带「真实性评级 + 数据置信度 + 来源溯源」的情报报告——这家公司靠不靠谱、在招什么岗、面试会问什么、待遇怎么样。

给求职者（尤其在校生/找实习的人）用的 AI 技能（Skill），纯公开数据、不依赖付费 API。**支持中国大陆 + 全球主流市场**：美国 / 英国 / 日本 / 韩国 / 俄罗斯 / 法国 / 德国（Tier 1，含本地语言报告模板）以及加拿大 / 澳大利亚 / 新加坡 / 中国香港 / 中国台湾 / 印度 / 巴西 / 西班牙 / 意大利 / 荷兰等（Tier 2）。

**报告语言**：默认跟随你提问的语言（中文问 → 中文，英文问 → 英文）；用日 / 韩 / 法 / 俄 / 德文提问或要求「用当地语言」→ 整篇用当地语言模板输出；报告语言与公司所在国语言不同时，自动附一段**当地语言速览**。

**本地来源是硬要求**：每个国家优先用当地官方登记处、当地招聘平台、当地员工评价站；报告里有固定「本地权威来源核查」区块，写清哪些来源拿到了、哪些没拿到及原因（需登录 / 付费墙 / 无法访问 / 搜不到）。**拿不到当地官方源时会明说并降低置信度，不编造。**

> 适用产品：任何支持 `SKILL.md` 协议（一套给 AI 助手的技能说明文件）的 AI 助手，如 WorkBuddy、Claude Code、Cursor 等。
> 🌐 English quick start: jump to [English](#english). Works for both Chinese and overseas companies.

---

## 它解决什么问题

- **「这公司靠谱吗？」** 很多小公司/实习岗看着像那么回事，实际参保 0 人、收费实习、培训贷。本技能用工商 + 司法 + 舆情 + 参保人数交叉核验，给出 **A/B/C/D 四级真实性结论 + 0–100 打分**，而不是罗列一堆工商字段让你自己看。
- **「它在招什么岗、我能不能投？」** 按 校招 / 实习 / 社招 三类整理在招岗位，逐岗给「硬性要求 / 隐性要求 / 门槛判断（收不收大一、卡不卡双非、要不要硕士）」，并识别假岗位。
- **「面什么、给多少、加不加班？」** 面经高频题 + 上班制度/福利（区分「标称」和「员工实测」）。
- **可选：简历匹配** 给了简历或 JD 时，抽关键词算命中率、按 JD 重排经历（**只重组不编造**），输出 ATS 友好版建议。
- **「不知道投哪家？我只会 XX，在 XX 城市」** 反向找岗：输入 **技能 + 城市**，按 **大型 / 中型 / 小型** 分层列出正在招人的公司，每家做真实性初筛，**皮包公司、外包、收费实习直接剔到「避坑区」**，不进推荐清单。

## 报告长什么样

顶部先给结论，再给证据：

```markdown
# 星河智控（深圳）有限公司 · 企业情报报告
> 检索日期：2026-12-20 ｜ 主要来源：爱企查 / 企查查 / 公司官网 / BOSS 直聘 / 牛客网
> 真实性结论：A 可信（总分 91/100）
> 数据置信度：高（多源一致）

## 0. 一句话结论
- 这是家什么公司：……
- 能不能去 / 要不要投：……

## 一、工商基础信息
| 字段 | 内容 | 来源 |
|------|------|------|
| 公司名字（全称） | 星河智控（深圳）有限公司 | 爱企查，2026-12-20 |
| 注册资本（认缴/实缴） | 3000 万（实缴 1200 万） | 爱企查，2026-12-20 |
| 人员规模（参保人数） | 参保 86 人（官网称 200+） | 爱企查，2026-12-20 |
…

## 二、真实性核验
| 核验维度 | 观察 | 得分 |
| 实体经营证据 | 参保 86 人，有官网/产品/客户案例 | 18/20 |
…

## 三～七、融资轮次 / 股权关系 / 在招岗位 / 面试题 / 待遇
```

完整样例（虚构演示数据）：
- [`examples/sample_ai_company.md`](examples/sample_ai_company.md) —— A 级正常公司
- [`examples/sample_high_risk.md`](examples/sample_high_risk.md) —— D 级高风险公司（收费实习套路）

## 和「让 AI 查一下这家公司」有什么区别

| 普通问法 | 本技能 |
|---|---|
| 想到哪查到哪，来源不明 | 固定 7 大流程 + 必查清单，关键字段 ≥2 源交叉验证 |
| 罗列工商字段，不给结论 | 顶部必有 **A/B/C/D 真实性评级 + 置信度** |
| 数据不标时间，过时了不知道 | 每条数据带 `(来源，YYYY-MM-DD)` |
| 搜不到就编 | 硬性规则：搜不到写「未检索到」，来源冲突写两方 |
| 不管真假岗位 | 30 项红旗清单：空壳、劳务派遣、培训贷、收费实习、拉人头岗 |
| 只查公司 | 可选打通 JD → 简历匹配 → 面试题 |

## 零代码版：不会 Python、不装任何环境也能用

本技能的「本体」是一组 markdown 文档（给 AI 读的说明书）；`scripts/` 里的 Python 脚本只是可选附加工具，**不跑脚本，技能照样完整可用**。

| 你的情况 | 怎么用 |
|---|---|
| 已用 WorkBuddy / Claude Code 等支持 Skill 的工具 | 把 `company-intel` 文件夹放进 skills 目录 → 对话里说「用 company-intel 查一下 XX 公司」。报告检查、汇总都由 AI 自己做，不用碰命令行 |
| 没装这些工具，只想试用 | 打开任意 AI 聊天框（豆包 / Kimi / ChatGPT / Claude 均可）→ 把 `SKILL.md` 全文复制粘贴进去 → 末尾加一句「请严格按这份说明帮我查 XX 公司，用大白话解读」 |
| 想要能直接发的 PDF / Word | 对 AI 说「把这份报告排成可打印版 HTML」，浏览器 Ctrl+P 另存为 PDF；或让它直接输出 Word 版 |

- 不会运行脚本时：AI 会改用 `references/quickstart-nocode.md` 里的「人工自检清单」核对报告，效果等价。
- 文科/非技术岗同样适用：岗位解读不依赖技术栈，运营、市场、HR、行政岗照常输出。

详见 [`references/quickstart-nocode.md`](references/quickstart-nocode.md)。

## 安装

### 方式 1：复制到技能目录（推荐）

```bash
# WorkBuddy / Claude Code 等
git clone https://github.com/wuyue808013/company-intel.git
cp -r company-intel ~/.workbuddy/skills/company-intel
```

Windows 可直接把仓库文件夹复制到 `C:\Users\<你的用户名>\.workbuddy\skills\` 下（保持 `company-intel\SKILL.md` 结构）。

### 方式 2：手动下载

下载本仓库 ZIP → 解压 → 把 `company-intel` 文件夹放进上面的 `skills` 目录即可。重新打开会话后生效。

## 使用

直接用自然语言说：

- `用 company-intel 查一下 XX 公司，我想投它的实习`
- `XX 公司是不是外包/皮包公司？靠谱吗？`
- `XX 公司现在在招什么岗位？我大二，能投哪些？`
- `我会 STM32 和 Python，想在广州/深圳找嵌入式实习，按规模列一下值得投的正常公司（不要皮包公司）`
- `按我的技能（新媒体运营）在广州找 20–200 人的正常公司，要真的在招人的`
- `这是我投的岗位 JD 和我的简历，帮我看看匹配度、按它重排一下简历`
- **查外国公司（本地来源 + 当地语言）**：
  - `用 company-intel 查一下 任天堂，我想投日本组込み实习，用日语写报告`
  - `「スズキ株式会社」を現地語で調査して（法人番号・EDINET・ハローワーク・OpenWork を使って）`
  - `Check 삼성전자 for me — use DART, 사업자등록번호, 사람인, 잡플래닛; write in Korean`
  - `Vérifie la société [X] en France : SIREN, INPI, BODACC, France Travail, Glassdoor FR — réponds en français`
  - `Проверь компанию [X] по ЕГРЮЛ, ГИР БО, hh.ru — ответь по-русски`
  - `查一下 [德国公司] 靠不靠谱，用德语出报告（Handelsregister / Bundesanzeiger / StepStone / Kununu）`
  - 也可以用中文问外国公司 → 出中文报告 + 当地语言速览

## 仓库结构

```
company-intel/
├─ SKILL.md                     # 主流程与中文输出模板（AI 读取的入口）
├─ README.md
├─ LICENSE                      # MIT
├─ CHANGELOG.md
├─ references/
│  ├─ data-sources.md           # 中国：各字段去哪查、检索式、反爬应对
│  ├─ data-sources-global.md    # 海外通用：注册处、SEC、Glassdoor 等
│  ├─ countries.md              # 多国本地数据源 + 本地语言适配 + 来源拿不到时的降级协议
│  ├─ template-en.md            # 英文报告模板
│  ├─ template-ja.md            # 日语报告模板
│  ├─ template-ko.md            # 韩语报告模板
│  ├─ template-fr.md            # 法语报告模板
│  ├─ template-ru.md            # 俄语报告模板
│  ├─ template-de.md            # 德语报告模板
│  ├─ credibility.md            # 真实性评分表（100 分 6 维）、红旗清单、评级标准（含各国口径）
│  ├─ job-search.md             # 岗位查找、门槛判断、假岗位识别
│  ├─ job-discovery.md          # 反向找岗：技能+城市 → 按规模列正常公司（含避坑区）
│  ├─ quickstart-nocode.md      # 零代码上手指南 + 人工自检清单
│  └─ resume-match.md           # 简历匹配与重排规则（可选）
├─ scripts/
│  ├─ scorecard.py              # 报告自检（支持中/英/日/韩/法/俄/德 7 种语言，0–100 分）
│  ├─ gap.py                    # 简历 vs JD 关键词命中率粗算
│  └─ render.py                 # Markdown 报告 → 单文件 HTML（可打印 PDF）
└─ examples/
   ├─ sample_ai_company.md      # A 级样例（中文）
   ├─ sample_high_risk.md       # D 级样例（中文）
   ├─ sample_en_company.md      # A 级样例（英文）
   └─ sample_ja_company.md      # A 级样例（日文 · 日本公司格式）
```

## English

Company Intelligence works for **mainland China and global markets** — Tier 1 with full local-language templates: **US, UK, Japan, South Korea, Russia, France, Germany**; Tier 2 (local registries + local job boards, English/Chinese report): Canada, Australia, Singapore, Hong Kong China, Taiwan China, India, Brazil, Spain, Italy, Netherlands and more.

**Report language**: follows your question by default (English question → English report). Ask in Japanese / Korean / French / Russian / German — or say "write it in the local language" — and you get a full local-language report from the matching template (`template-ja.md` / `template-ko.md` / `template-fr.md` / `template-ru.md` / `template-de.md`). If the report language differs from the company's country language, a short local-language snapshot is appended.

**Local sources are mandatory**: every country starts from its **own** official registry, local job boards and local review sites (e.g. Japan: 法人番号公表サイト / EDINET / ハローワーク / OpenWork; Korea: DART / 인터넷등기소 / 사람인 / 잡플래닛; Russia: ЕГРЮЛ / ГИР БО / hh.ru; France: annuaire-entreprises.data.gouv.fr / INPI RNE / BODACC / France Travail; Germany: Handelsregister / Bundesanzeiger / StepStone / Kununu; UK: Companies House; US: state registry / SEC EDGAR). International aggregators (OpenCorporates, LinkedIn, Glassdoor global) are supplements only. The report always includes a **Local Sources Check** block: what was obtained, what was not, and why (login wall / paywall / blocked / no result / language). **If local official sources cannot be retrieved, the report says so and downgrades data confidence — never "High".**

**What it does**

- **Verdict first**: credibility grade **A–D** + 0–100 score + data-confidence level, on top of the report.
- **Credibility check** (must-do): registration facts, headcount vs claimed size, recruiting entity consistency, court/regulator records, employee complaints; every fact carries a source + retrieval date; missing data is labelled "Not found", never invented.
- **Open roles**: campus / internship / full-time, each with location, salary (if public), posting date, source and an **Eligibility** call (year in school, degree, work authorization / visa sponsorship).
- **Interview questions** (general ≥ 3 + role-specific) and working-hours/benefits from public reviews.
- **Resume match** (optional): reorders your real experience to a JD — never fabricates anything.
- **Reverse job search** (optional): give your skills + city and get credible companies hiring there, grouped by size, with an "avoid list" for red-flag employers.

**Local data sources** (free/public): country-specific registries and regulators (see [`references/countries.md`](references/countries.md)), UK Companies House, SEC EDGAR, OpenCorporates, Crunchbase / Dealroom, local courts and regulators, local job boards (StepStone, Welcome to the Jungle, hh.ru, 사람인, ハローワーク, Reed, Handshake, …), local review sites (Kununu, Glassdoor FR, 잡플래닛, OpenWork, …), Blind / Levels.fyi. Generic list and query templates: [`references/data-sources-global.md`](references/data-sources-global.md) and [`references/countries.md`](references/countries.md).

**Try it**

```
Use company-intel to check whether Acme Robotics Inc. is legit — I'm a freshman applying for an embedded internship.
Find open campus and internship roles at Stripe and tell me if they accept first-year students.
Show me the interview questions and working hours for [company].
I know embedded C and Python — list credible companies hiring internships in Boston, grouped by size (no sketchy employers).
Check 任天堂 in Japan using 法人番号 / EDINET / ハローワーク / OpenWork and write the report in Japanese.
Vérifie [société] en France (SIREN, INPI, BODACC, France Travail, Glassdoor FR) et réponds en français.
Проверь [компанию] по ЕГРЮЛ, ГИР БО, hh.ru и ответь по-русски.
Prüfe [Firma] in Deutschland (Handelsregister, Bundesanzeiger, StepStone, Kununu) und antworte auf Deutsch.
```

No Python required: paste `SKILL.md` into any AI chat box and ask (see the中文「零代码版」section). Optional scripts are standard-library only (Python 3.8+).

**Example output**: [`examples/sample_en_company.md`](examples/sample_en_company.md) (English), [`examples/sample_ja_company.md`](examples/sample_ja_company.md) (Japanese) — fictional companies, demo only.

## 可选脚本（不会 Python 可跳过）

以下全部为**可选增强**，需要 Python 3.8+，无第三方依赖（纯标准库）。不装 Python、不跑它们，技能照常工作——直接看上面「零代码版」。

```bash
# 1. 自检一份报告是否达标（<70 分退出码 1，可接 CI）
python scripts/scorecard.py examples/sample_ai_company.md

# 2. 简历 vs JD 关键词命中率（内置嵌入式/软件/数据/通用词表，可自行改词表）
python scripts/gap.py --jd "岗位要求：熟悉 STM32、C 语言、UART…" --resume "简历：做过 STM32 小车、YOLO 项目…"

# 3. 把报告转成 HTML（浏览器打开 → 打印 → 另存为 PDF）
python scripts/render.py examples/sample_ai_company.md
```

## 准确性说明与免责声明

- 所有数据来自公开渠道（中国：爱企查、企查查/国家企业信用信息公示系统、IT 桔子、BOSS 直聘、牛客、看准网、黑猫投诉等；海外：各国官方登记处与监管/交易所披露、当地招聘平台、当地员工评价站、SEC EDGAR、Companies House、OpenCorporates、Crunchbase、CourtListener、Glassdoor、Indeed 等），**免费公开数据会有滞后与缺口**。
- **当地官方来源拿不到时，报告会明确写出（未取得 / 原因 / 替代来源）并降低数据置信度**，不会假装核实过；只用国际聚合站的结论最高 C 级。
- Tier 2 国家（西班牙、意大利、荷兰、巴西、中东、东南亚等）**没有本地语言模板**，报告按中文 / 英文输出，需要当地语言时仅给英文速览并注明「暂无该国语言模板」。
- 报告中的真实性评级是**基于公开信息的推断**，不构成对任何企业的法律定性或投资建议。
- 只使用公开页面，不登录、不绕过验证码、不做高频抓取。
- 只查企业公开信息，不查个人隐私、不做人肉调查。
- 工商信息以[国家企业信用信息公示系统](https://www.gsxt.gov.cn/)为准，薪酬与 offer 以实际为准。
- `examples/` 中的公司为化名、数据为虚构演示，非真实公司。

## 路线图 / 贡献

- 欢迎 issue 反馈：数据源失效、评分权重不合理、想加的新维度（如「实习协议风险点」「到手工资估算」）。
- 想改词表/评分表直接 PR：所有规则都在 `references/` 的 markdown 里，改文档即生效。

## License

[MIT](LICENSE) © wuyue808013
