# 海外数据源清单与检索模板（Global / Overseas）

适用：公司注册地或主要经营地在**中国大陆以外**（美国、英国、欧盟、加拿大、澳大利亚、新加坡、中国香港等）。
检索方式同 `data-sources.md`：WebSearch 定位页面 → WebFetch 抓公开正文；反爬或登录墙时改用搜索摘要多片段拼合，并在报告注明「某站未直连，以某来源为准」。

**先判地区**：看公司名、注册地址、官网域名（.com / .co.uk / .de / .io 等）、股票交易所、用户给的地域。拿不准就先搜一次确认，再决定用本文件还是 `data-sources.md`。

---

## 一、注册 / 工商基础信息

### 美国（US）

| 字段 | 首选源 | 备注 |
|---|---|---|
| 法定全称 / 实体类型 | 各州 Secretary of State 企业查询（Delaware / California / New York 等）、OpenCorporates | 常见 Inc. / LLC / LP / C-Corp |
| 注册号 / 成立日期 / 状态 | 州务卿注册处、OpenCorporates | 状态：Active / Dissolved / Revoked / Suspended |
| 注册地址 / 注册代理 | 州注册处 | **美国注册代理地址是常规做法，不单独当红旗**（与国内「集中办公区」不同） |
| 授权股本 / 股权结构 | 州注册文件、S-1、10-K | 美国无「注册资本 / 实缴」概念，用 entity type + authorized shares 替代 |
| 上市信息 | SEC EDGAR（10-K / 10-Q / S-1 / DEF 14A） | 记 ticker + 交易所（NYSE / NASDAQ） |
| 员工数 | 10-K「Employees」章节、LinkedIn 公司页人数区间、Glassdoor | 10-K 数字最硬；LinkedIn 是区间值，注明是口径 |
| 高管 / 董事 | DEF 14A「Directors and Executive Officers」、官网 leadership 页、LinkedIn | |

检索式：
- `"{公司}" site:opencorporates.com`
- `"{公司}" Secretary of State business search`
- `"{公司}" site:sec.gov 10-K`
- `"{公司}" annual report employees`
- `"{公司}" crunchbase`

### 英国（UK）

| 字段 | 首选源 | 备注 |
|---|---|---|
| 公司名 / 公司号 / 状态 | Companies House `find-and-update.company-information.service.gov.uk` | 免费、权威：注册号、注册地址、成立日期、state（Active / Dissolved / Liquidation） |
| 董事 / PSC（实益控制人） | Companies House「Officers」「Persons with significant control」 | |
| 财务 / 员工数 | Companies House「Filing history」「Accounts」 | 部分公司需付费下载报告 |

检索式：`"{公司}" site:find-and-update.company-information.service.gov.uk`、`"{公司}" Companies House accounts`

### 欧盟 / 其他国家与地区

> 日本 / 韩国 / 俄罗斯 / 法国 / 德国 已升级为 Tier 1，**详细来源、口径与语言模板见 `references/countries.md`**（这里只留速查）。

- **日本**：法人番号公表サイト（`houjin-bangou.nta.go.jp`）、法務省登記、EDINET（`disclosure2.edinet-fsa.go.jp`）、TDnet；招聘 ハローワーク / リクナビ / Wantedly；评价 OpenWork / 転職会議
- **韩国**：대법원 인터넷등기소（`iros.go.kr`）、국세청 사업자등록번호 조회、DART（`dart.fss.or.kr`）、KIND；招聘 사람인 / 잡코리아 / 원티드；评价 잡플래닛 / 블라인드 / 크레딧잡
- **俄罗斯**：ЕГРЮЛ（`egrul.nalog.ru`）、ГИР БО（`bo.nalog.ru`）、e-disclosure.ru、MOEX；聚合 Rusprofile / Checko；招聘 hh.ru / SuperJob / Habr Career（LinkedIn 在俄被屏蔽）；评价 Dream Job
- **法国**：annuaire-entreprises.data.gouv.fr、INPI RNE（`data.inpi.fr`）、Infogreffe、Pappers、BODACC；招聘 France Travail / Welcome to the Jungle / Apec / JobTeaser；评价 Glassdoor FR / Indeed avis
- **德国**：Handelsregister（`handelsregister.de`）、Unternehmensregister、Bundesanzeiger、North Data；招聘 StepStone / Arbeitsagentur / Xing / Absolventa；评价 Kununu
- **荷兰**：KVK（`kvk.nl`）
- **加拿大**：Corporations Canada + 省级注册处
- **澳大利亚**：ABN Lookup（`abr.business.gov.au`）、ASIC
- **新加坡**：ACRA BizFile（`bizfile.gov.sg`，部分查询付费）
- **中国香港**：公司注册处 ICRIS / 网上查册中心（`e-services.cr.gov.hk` 或 `icris.cr.gov.hk`）
- **中国台湾**：商工登記公示資料查詢服務（`findbiz.nat.gov.tw`）
- **全球聚合**：OpenCorporates（`opencorporates.com`）——**只作补充（L4），不能单独作为 A/B 级依据**

检索式：`"{公司}" company registration {国家}`、`"{公司}" site:opencorporates.com`，以及 `countries.md` 第六节的当地语言检索词。

---

## 二、真实性核验（补充源）

| 维度 | 来源 | 检索式 / 说明 |
|---|---|---|
| 诉讼 / 司法记录 | 美国 CourtListener / RECAP（免费）、PACER（付费）、州法院案件查询；英国 Find a Case；欧盟各国法院 | `"{公司}" lawsuit`、`"{公司}" court records` |
| 监管处罚 | 美国 FTC（ftc.gov）、SEC litigation releases、州总检察长；英国 FCA / CMA；欧盟竞争监管 | `"{公司}" FTC complaint`、`"{公司}" SEC enforcement` |
| 制裁 / 排除名单 | OFAC SDN、SAM.gov exclusions | `"{公司}" OFAC` |
| 消费者投诉 | Better Business Bureau（bbb.org）、Trustpilot、Reddit、Glassdoor | `"{公司}" BBB complaints`、`"{公司}" scam` |
| 裁员 / 欠薪 | 新闻、layoffs.fyi、州 WARN notice 名单、Reddit | `"{公司}" layoffs`、`"{公司}" unpaid wages` |
| 未付实习 / 假实习 / 收费套路 | FTC 招聘诈骗提示、BBB Scam Tracker、Reddit、Glassdoor | `"{公司}" unpaid internship`、`"{公司}" training fee scam` |
| 招聘主体一致性 | 招聘页/合同主体 vs 注册实体；是否 staffing agency / EOR / 1099 合同 vs W-2 雇员 | `"{公司}" staffing agency hiring`、`"{公司}" W-2 1099` |
| 实控人 / 股权穿透 | SEC 13G/13D、DEF 14A、Companies House PSC、OpenCorporates | |

---

## 三、融资轮次

- **Crunchbase**（`crunchbase.com/organization/{slug}`）、**Dealroom**、**TechCrunch** 报道、公司新闻稿。
- 美国私募融资：**SEC Form D**（EDGAR 可查）。
- 付费补充（未接入就不用）：PitchBook、CB Insights。
- 检索式：`"{公司}" funding round Series`、`"{公司}" raises million`、`"{公司}" site:crunchbase.com`
- 口径：Pre-seed / Seed / Series A–F / Growth / IPO；写最近一轮时间、金额、领投方。

---

## 四、股权关系

- 美国上市公司：SEC EDGAR **10-K Exhibit 21**（子公司清单）、**DEF 14A**（主要股东）、**13D/13G**（持股 5%+）。
- 英国：Companies House **PSC** + Filing history。
- 子公司 / 对外投资：OpenCorporates、注册处、公司官网「subsidiaries」。
- 检索式：`"{公司}" subsidiaries 10-K Exhibit 21`、`"{公司}" shareholders`、`"{公司}" acquires`

---

## 五、高管

- SEC **DEF 14A**「Directors and Executive Officers」、公司官网 **leadership / about** 页、LinkedIn、Crunchbase People、融资/人事新闻。
- 区分：CEO / Chair / 法定代表人（美国无「法定代表人」概念，写 CEO 或 authorized officer）。

---

## 六、在招岗位

- **公司官方 careers 页**（Workday / Greenhouse / Lever / Ashby / SmartRecruiters）——最权威，JD 完整。
- **LinkedIn Jobs**、**Indeed**、**Glassdoor Jobs**。
- **Handshake**（北美校招）、**Wellfound / AngelList**（初创）、**Y Combinator「Work at a Startup」**。
- 检索式：`"{公司}" careers`、`"{公司}" internship`、`site:linkedin.com/jobs "{公司}"`、`site:indeed.com "{公司}"`
- 每个岗位记录：title、location、salary（若公开）、degree、experience、**posted/updated 日期**、source。页面没写日期就写「未标注发布时间（检索日 YYYY-MM-DD 在招）」。
- 时效：近 1–3 个月。

---

## 七、面试常见问题

- **Glassdoor**「Interview Questions」、**Blind**（`teamblind.com`）、**LeetCode Discuss**（SWE）、**Reddit**（r/cscareerquestions 等）、Levels.fyi。
- 来源注明「Glassdoor / Blind / Reddit 匿名样本，样本有限，仅供参考」。
- 通用题（自我介绍 / why this company / career plan / questions for interviewer）至少 3 条，样本少也要给。

---

## 八、上班制度与福利待遇

- **Glassdoor**（reviews / salaries / benefits）、**Indeed Reviews**、**Comparably**、**Blind**、**Levels.fyi**（SWE 分级薪酬）、**Payscale**。
- 海外常用表述：WLB（work-life balance）、on-call、PTO、equity / RSU、401(k)、visa sponsorship。
- 加班/工时多来自匿名员工反馈，标注「员工爆料，个体差异大」。

---

## 九、收费 / 授权增强（可选）

若用户已接入以下 Connector，优先用结构化数据：
- Crunchbase Pro / Dealroom / PitchBook（融资与公司库）
- PACER / CourtListener API（司法）
- OpenCorporates API（注册数据）
未接入时只用公开网页，并在报告注明「未接入付费数据源」。

---

## 十、抓取注意事项（global）

- 只抓公开页面；不登录、不绕过验证码、不抓付费墙内容。
- **不要硬套中国字段**：美国/英国公司没有「注册资本（认缴/实缴）」「参保人数」「法定代表人」概念。
  - 用 entity type + authorized shares（或 Companies House accounts）替代注册资本；
  - 用 10-K「Employees」/ LinkedIn 人数区间 / Companies House 文件替代参保人数；
  - 用 CEO / director / authorized officer 替代法定代表人。
- **美国注册代理地址是常态**，不要当作「虚拟地址」红旗；英国注册地址同样常见注册代理处。
- 来源可信度排序：官方注册处 / SEC 文件 > 公司官网 > 主流媒体 > Glassdoor / Blind / Reddit（员工匿名爆料，需标注）。
- 数字：LinkedIn 人数是区间（如 51–200），写区间并注口径；不要凑整。
- 日期统一 `YYYY-MM-DD`；只到月份写 `YYYY-MM`。
- URL、岗位编号、帖子 ID、案件编号必须是检索原文里实际出现的；写不出就写「站名 + 标题」，**绝不编造**。
