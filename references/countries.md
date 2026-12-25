# 多国本地数据源与本地语言适配（countries）

适用：公司注册地或主要经营地在**中国大陆以外**。本文件解决三件事：① 这个国家该用哪些**当地可靠来源**；② 报告用**哪种语言**；③ **查不到 / 拿不到当地来源时怎么写**。

检索方式同 `data-sources.md`：WebSearch 定位 → WebFetch 抓公开页面；遇到登录墙 / 付费墙 / 反爬，改用搜索摘要多片段拼合，并在报告里写明「某站未直连，以某来源为准」。

**先判国家**：看公司全称、注册地址、官网域名（`.jp` / `.co.kr` / `.ru` / `.fr` / `.de` / `.co.uk` …）、上市交易所、招聘页语言、用户给的地域。拿不准就先搜一次确认。

---

## 一、支持级别总览

| 级别 | 国家 / 地区 | 当地语言 | 语言模板 | 数据源 |
|---|---|---|---|---|
| **Tier 1（完整支持）** | 日本 | 日语 | `template-ja.md` | 本文件第四节 |
| | 韩国 | 韩语 | `template-ko.md` | 本文件第四节 |
| | 俄罗斯 | 俄语 | `template-ru.md` | 本文件第四节 |
| | 法国 | 法语 | `template-fr.md` | 本文件第四节 |
| | 德国 | 德语 | `template-de.md` | 本文件第四节 |
| | 英国 | 英语 | `template-en.md` | 第四节 + `data-sources-global.md` |
| | 美国 | 英语 | `template-en.md` | `data-sources-global.md` |
| **Tier 2（可查，无本地语言模板）** | 加拿大、澳大利亚、新加坡、中国香港、中国台湾、印度、巴西、西班牙、意大利、荷兰、瑞士、瑞典、墨西哥、阿联酋、越南、泰国、印尼、马来西亚、菲律宾等 | 当地语言（部分为英语） | 无 → 用中文 / 英文模板 + 英文快照 | 第五节 |
| **中国大陆** | 中国 | 中文 | `SKILL.md` 内嵌模板 | `data-sources.md` |

**Tier 2 的诚实边界**：没有对应语言的完整模板时，**不要硬写**（语法错误比语言切换更减分）。主报告用用户语言（中 / 英），如需当地语言版本，仅给 5–10 行英文 / 当地语言摘要并注明「暂无该国完整模板」。

---

## 二、什么算「当地可靠来源」（来源分级，写报告时按这个排序）

| 级别 | 类型 | 例子 | 用法 |
|---|---|---|---|
| **L1 官方** | 企业登记处、税务机关、证券监管 / 交易所披露、法院、劳动 / 市场监管 | 日本 法人番号公表サイト / EDINET；韩国 DART / 대법원 인터넷등기소；俄罗斯 ЕГРЮЛ / ГИР БО；法国 INPI RNE / BODACC；德国 Handelsregister / Bundesanzeiger；英国 Companies House；美国 SEC EDGAR | **必须优先用**；注册、资本、高管、员工数、上市、破产/处罚以它为准 |
| **L2 本地招聘 / 官网** | 公司本地官网 careers、当地主流招聘平台 | ハローワーク / リクナビ；사람인 / 잡코리아；hh.ru；France Travail / Welcome to the Jungle；StepStone；Reed / Gradcracker | 在招岗位、门槛、发布时间以它为准 |
| **L3 本地口碑 / 媒体** | 当地员工评价站、薪资站、当地新闻、法院公告 | OpenWork / 転職会議；잡플래닛 / 크레딧잡；Dream Job / Habr；Glassdoor FR；Kununu；Glassdoor UK | 加班、欠薪、收费实习等舆情；标注「匿名样本，个体差异大」 |
| **L4 国际聚合** | OpenCorporates、LinkedIn、Glassdoor 全球站、Crunchbase、Indeed 全球站 | — | **只能补充，不能单独作为「真实性 A/B」的依据** |

**硬规则**：
- 注册 / 资本 / 法人 / 员工数 / 上市状态 → 至少 1 条 **L1**，最好 2 条独立来源。
- 岗位 → 至少 1 条 **L2**；只有 LinkedIn / Indeed 全球站搜到的，要写「仅在国际平台检索到，未见当地平台/官网佐证」。
- 员工评价 / 加班 / 欠薪 → 优先 **L3 本地评价站**（当地语言才能搜到的往往最真实）；只用英文站的要注明。
- **不得用英文二手摘要代替当地官方来源**；只靠 L4 得不出 A/B → 最高只能给 C，且置信度 ≤ 中。

---

## 三、当地来源拿不到时：降级协议（必须写进报告）

| 情况 | 报告里必须怎么写 | 置信度 |
|---|---|---|
| 当地官方登记处查不到该公司（未注册 / 名称不符 / 搜索无结果） | 「在当地官方登记处（xx）未检索到该公司，可能名称有误或并非当地注册实体；已核对：…（尝试的检索词）」——**不能直接写「不存在/骗子公司」** | ≤ 低 |
| 官方站需要登录 / 付费 / 验证码 / 不向公众开放 | 「xx 站需登录/付费/验证码，未能直接打开；本次未取得该来源」+ 写出替代来源 | ≤ 中 |
| 官方站境外访问不稳定 / 被屏蔽 / 打不开 | 「xx 站本次无法访问（原因：…）；已改用搜索摘要 / 替代来源」 | ≤ 中 |
| 当地语言关键词搜不到 | 必须**换成当地语言关键词再试一次**（见第六节）；仍无结果才写「以当地语言检索（词：…）仍未检索到」 | ≤ 中 |
| 当地招聘平台 0 条在招岗位 | 「未检索到当地平台在招岗位（已查：…）；国际平台可见 N 条，未获当地平台佐证」——**不得用国际站岗位冒充当地在招** | 按实际 |
| 只有国际聚合站（L4）有资料 | 「仅国际聚合站（OpenCorporates / LinkedIn 等）有记录，未核实当地官方登记」；**最高 C 级** | ≤ 中 |
| 报告语言没有模板（Tier 2 小语种） | 「暂无该国语言模板，未输出当地语言全文」（可附英文摘要） | — |

**报告必须固定的区块**（每种语言模板里已放好，不能删）：

| 语言 | 区块标题 |
|---|---|
| 中文 | `## 本地权威来源核查` |
| 英文 | `## Local Sources Check` |
| 日语 | `## 現地の信頼できる情報源の確認` |
| 韩语 | `## 현지 신뢰 출처 확인` |
| 法语 | `## Vérification des sources locales` |
| 俄语 | `## Проверка местных источников` |
| 德语 | `## Prüfung lokaler Quellen` |

区块内逐项写：来源名 ｜ 取得情况（已取得 / 部分取得 / 未取得）｜ 说明（拿到了什么 / 为什么拿不到 / 用什么替代）。

---

## 四、Tier 1 国家详情

### 日本（JP · 日语）

| 项目 | 当地可靠来源 | 说明 |
|---|---|---|
| 法人登记 / 法人番号 | 国税庁「法人番号公表サイト」`houjin-bangou.nta.go.jp`（免费：法人番号、商号、所在地、法人種別）；法務省 登記情報提供サービス（登记事项证明，付费） | 法人番号 13 位；确认商号与品牌名是否一致（如「○○株式会社」运营品牌「△△」） |
| 上市 / 财报 | 金融庁 **EDINET**（`disclosure2.edinet-fsa.go.jp`）有価証券報告書：従業員数、資本金、大株主、関係会社；**TDnet** 適時開示 | 上市公司以有報为准 |
| 破产 / 信用 | 帝国データバンク（TDB）、東京商工リサーチ（TSR）（付费报告，公开新闻可用）；官報公告（解散・破産） | 免费只能看到新闻与倒産情報摘要 |
| 司法 / 监管 | 裁判所「裁判例検索」（`courts.go.jp`）；公正取引委員会、消費者庁、労働基準監督署 | 劳动基准监督处罚信息较少公开 |
| 在招岗位 | 公司 採用ページ、ハローワークインターネットサービス（`hellowork.mhlw.go.jp`）、リクナビ / マイナビ（新卒）、Wantedly、doda、エン転職、Indeed Japan | 新卒採用 / インターン / 中途 三类 |
| 员工评价 / 薪资 | **OpenWork**（`openwork.jp`）、**転職会議**（`jobtalk.jp`）、Indeed 口コミ、ライトハウス | 残業・離職率・年収 数据常在这里 |
| 口径替代 | 資本金（capital）、従業員数、代表取締役（=CEO/法人代表）、本店所在地、上場（東証プライム / スタンダード / グロース） | 日本没有「参保人数」，用従業員数（有報 / 官网 / 求人票） |
| 本地红旗 | 名義貸し（借名经营）、業務委託 / 偽装請負、無給インターンの実質就労、サービス残業・パワハラ（ブラック企業）、高収入・未経験OK 的勧誘、紹介手数料 | 日本实习多无薪属常见，但**实质从事工作却不付工资**要标红旗；收费介绍/培训直接 D |

日语检索词：`「{会社名}」 法人番号`、`「{会社名}」 登記 本店`、`「{会社名}」 有価証券報告書 従業員`、`「{会社名}」 採用 インターン`、`「{会社名}」 評判 残業`、`「{会社名}」 倒産`、`「{会社名}」 行政処分`。

### 韩国（KR · 韩语）

| 项目 | 当地可靠来源 | 说明 |
|---|---|---|
| 法人登记 | 大法院 **인터넷등기소**（`iros.go.kr`）법인등기부（付费）；국세청 **사업자등록번호 조회**（사업자状态：계속사업자 / 폐업） | 사업자등록번호 10 位、법인등록번호 13 位 |
| 上市 / 财报 | 金融监督院 **DART**（`dart.fss.or.kr`）사업보고서：직원 수、자본금、최대주주、계열회사；거래소 **KIND**（`kind.krx.co.kr`） | KOSPI / KOSDAQ / KONEX |
| 破产 / 信用 | NICE평가정보、한국기업데이터(KED)（付费）；법원 파산·회생 공고 | |
| 司法 / 监管 | 대법원 종합법률정보（`glaw.scourt.go.kr`）判例；공정거래위원회 제재；고용노동부（劳动） | |
| 在招岗位 | 公司 채용ページ、**사람인**（`saramin.co.kr`）、**잡코리아**（`jobkorea.co.kr`）、**원티드**（`wanted.co.kr`）、인크루트、잡플래닛 공고、공공기관은 잡알리오 | 신입（校招）/ 인턴（实习）/ 경력（社招） |
| 员工评价 / 薪资 | **잡플래닛**（`jobplanet.co.kr`）、**블라인드**（`teamblind.com/kr`）、**크레딧잡**（`creditjob.co.kr`）、**캐치**（`catch.co.kr`） | 크레딧잡 有平均年薪 |
| 口径替代 | 자본금、직원 수、대표이사、본점 소재지、시가총액 | 无「参保人数」，用 직원 수（DART / 招聘页） |
| 本地红旗 | 다단계·취업 사기（교육비/보증금 요구）、무급 인턴（实际劳动者应得最低工资）、파견·용역（근로자파견법）、프리랜서 계약（3.3% 사업소득 代替 근로계약）、"경력만" 但高价培训、"보험/설계사" 包装成 정규직 | 收费培训 / 押金 / 拉人头直接 D |

韩语检索词：`「{회사명}」 사업자등록번호`、`「{회사명}」 법인등기`、`「{회사명}」 사업보고서 직원`、`「{회사명}」 채용 인턴`、`「{회사명}」 리뷰 연봉`、`「{회사명}」 폐업`、`「{회사명}」 제재`。

### 俄罗斯（RU · 俄语）

| 项目 | 当地可靠来源 | 说明 |
|---|---|---|
| 法人登记 | 联邦税务局 **ЕГРЮЛ / ЕГРИП**（`egrul.nalog.ru`）：ИНН（10/12 位）、ОГРН（13/15 位）、注册地址、经理、状态；**ГИР БО**（`bo.nalog.ru`）财务报表 | 免费；выписка 为官方摘录 |
| 上市 / 披露 | **e-disclosure.ru**（Интерфакс 披露）、**MOEX**（`moex.com`） | |
| 信用 / 聚合 | **Rusprofile**（`rusprofile.ru`）、**Checko**（`checko.ru`）、СПАРК（付费） | 聚合站，需回查 ЕГРЮЛ |
| 司法 / 监管 | **Картотека арбитражных дел**（`kad.arbitr.ru`）、**ФССП**（`fssp.gov.ru`，执行程序）、sudact.ru；ФАС（`fas.gov.ru`）、Роструд（`онлайнинспекция.рф`）、Роскомнадзор | |
| 在招岗位 | 公司 карьера 页面、**hh.ru**（`hh.ru`）、**SuperJob**（`superjob.ru`）、**Habr Career**（`career.habr.com`）、Avito Работа | **LinkedIn 在俄罗斯被屏蔽，不作为本地来源** |
| 员工评价 / 薪资 | **Dream Job**（`dreamjob.ru`）、hh.ru 公司页员工评价、Otzovik、VC.ru、Habr | |
| 口径替代 | уставный капитал、среднесписочная численность、генеральный директор、юридический адрес、ИНН/ОГРН | |
| 本地红旗 | 「фирма-однодневка」（空壳）、массовый адрес（集中注册地址）、номинальный директор（挂名法人，注册人异常）、зарплата в конверте（现金发薪逃税）、**договор ГПХ / самозанятый 代替 трудовой договор**、要求 паспорт 原件、收费「трудоустройство / обучение」 | 俄罗斯站对境外访问可能不稳定；打不开就按第三节写「无法访问」 |

俄语检索词：`「{компания}」 ИНН ОГРН`、`「{компания}」 выписка ЕГРЮЛ`、`「{компания}」 вакансии стажировка`、`「{компания}」 отзывы сотрудников`、`「{компания}」 суд`、`「{компания}」 банкротство`。

### 法国（FR · 法语）

| 项目 | 当地可靠来源 | 说明 |
|---|---|---|
| 企业登记 | **annuaire-entreprises.data.gouv.fr**（免费：SIREN / SIRET、dirigeants、效果人数区间）、**INPI RNE**（`data.inpi.fr`）、**Infogreffe**（`infogreffe.fr`，RCS 文书付费）、**Pappers**（`pappers.fr`） | SIREN 9 位 / SIRET 14 位；code NAF/APE |
| 破产 / 公告 | **BODACC**（`bodacc.fr`）：破产、变更、买卖公告 | |
| 上市 / 监管 | **AMF** 信息披露（`info-financiere.gouv.fr`）；Légifrance 判例（`legifrance.gouv.fr`） | |
| 在招岗位 | 公司 carrières 页面、**France Travail**（`francetravail.fr`）、**Welcome to the Jungle**（`welcometothejungle.com/fr`）、**Apec**（`apec.fr`，管理岗）、HelloWork、Indeed FR、**JobTeaser / Stage.fr**（实习与校招） | Stage（实习）/ Jeunes diplômés（校招）/ CDI（社招） |
| 员工评价 / 薪资 | Glassdoor FR、Indeed avis、Welcome to the Jungle、ChooseMyCompany | |
| 口径替代 | capital social、effectif（人数区间）、représentant légal / président、forme juridique（SAS / SARL / SA）、SIREN / SIRET | |
| 本地红旗 | **超过 2 个月的实习未依法支付 gratification**（法定约为社保小时上限的 15%）→ 违法信号；fausse offre d'emploi（假招聘）；formation payante / « payez pour être formé puis embauché »；用 auto-entrepreneur / prestataire 合同代替 CDI/CDD；travail dissimulé（不申报用工，URSSAF）；高压 VDI/porte-à-porte 包装成 CDI | Stage 是法国主要实习形式；**无薪且超过法定时长**要标红 |

法语检索词：`« {société} » SIREN`、`« {société} » annuaire entreprises dirigeants`、`« {société} » BODACC`、`« {société} » recrutement stage`、`« {société} » avis salariés`、`« {société} » procédure collective`。

### 德国（DE · 德语）

| 项目 | 当地可靠来源 | 说明 |
|---|---|---|
| 企业登记 | **Handelsregister**（`handelsregister.de`）、**Unternehmensregister**（`unternehmensregister.de`）；**Bundesanzeiger**（`bundesanzeiger.de`）财报 | HRB / HRA 号；Rechtsform（GmbH / AG / UG / GbR）；GmbH Stammkapital ≥ €25,000 |
| 信用 / 聚合 | **North Data**（`northdata.de`）、Creditreform（付费） | |
| 上市 / 监管 | BaFin、DGAP、Börse Frankfurt | |
| 在招岗位 | 公司 Karriere 页面、**StepStone**（`stepstone.de`）、**Arbeitsagentur Jobbörse**（`arbeitsagentur.de/jobsuche`）、**Xing**、LinkedIn、**Absolventa / Campusjäger**（校招与实习） | Praktikum（实习）/ Berufseinsteiger（校招）/ Berufserfahrene（社招）；Werkstudent 学生兼职 |
| 员工评价 / 薪资 | **Kununu**（`kununu.com`）、Glassdoor DE、Indeed Bewertungen | |
| 口径替代 | Stammkapital、Geschäftsführer（=CEO/法人代表）、Mitarbeiterzahl、USt-IdNr.、HRB/HRA | |
| 本地红旗 | **Scheinselbstständigkeit**（假自雇）、无薪实习滥用（只有学校强制实习 / 定向入职实习 / 6 周试工等法律允许情形成立，否则应付最低工资）、收费中介 / 「Ausbildung 要交钱」、Minijob 规避社保、Werkvertrag 代替正式雇佣 | |
| 司法 / 破产 | **insolvenzbekanntmachungen.de**（破产公告）、Handelsregister 处罚记录、BaFin | |

德语检索词：`"{Firma}" Handelsregister`、`"{Firma}" HRB`、`"{Firma}" Bundesanzeiger Mitarbeiter`、`"{Firma}" Stellenangebote Praktikum`、`"{Firma}" Kununu Bewertung`、`"{Firma}" Insolvenz`。

### 英国（UK · 英语）

见 `data-sources-global.md` 英国节。要点：**Companies House**（名称 / 公司号 / 状态 / directors / PSC / filing history / accounts）；司法 **Find Case Law**（`caselaw.nationalarchives.gov.uk`）与 **The Gazette**（`thegazette.co.uk`，破产公告）；监管 **FCA**（`register.fca.org.uk`）、HSE；招聘 **Reed**（`reed.co.uk`）、**Totaljobs**、**Indeed UK**、**Gradcracker**（`gradcracker.com`，工程校招）、Milkround、TargetJobs；评价 Glassdoor UK、Indeed、Trustpilot。口径：issued share capital、directors、PSC、registered office（常为注册代理地址，**不单独当红旗**）、average number of employees。本地红旗：无薪实习（如构成 worker 应得 NMW）、umbrella company、IR35 假自雇、收费培训 / 「pay for work」。

### 美国（US · 英语）

见 `data-sources-global.md`：州 Secretary of State、SEC EDGAR（10-K / DEF 14A / Form D）、OpenCorporates；CourtListener / PACER、FTC / SEC / 州总检察长、BBB；LinkedIn / Indeed / Glassdoor / Handshake / Wellfound；Glassdoor、Blind、Levels.fyi。

---

## 五、Tier 2 国家 / 地区（可查，但**无本地语言模板**）

下表只给「本地登记 / 官方源」与「本地岗位 / 口碑平台」；报告语言用中文或英文，若用户要当地语言全文 → 说明「暂无该国完整模板」。

| 国家 / 地区 | 本地登记 / 官方源 | 本地岗位 / 口碑平台 |
|---|---|---|
| 加拿大 | Corporations Canada + 省级注册处（Ontario / BC / Quebec 等） | Job Bank（`jobbank.gc.ca`）、Indeed CA、LinkedIn、Handshake；Glassdoor CA |
| 澳大利亚 | **ABN Lookup**（`abr.business.gov.au`）、ASIC | Seek（`seek.com.au`）、Indeed AU、GradConnection；Glassdoor AU |
| 新加坡 | **ACRA BizFile**（`bizfile.gov.sg`） | MyCareersFuture（`mycareersfuture.gov.sg`）、JobsDB、LinkedIn；Glassdoor SG |
| 中国香港 | 公司注册处 ICRIS / 网上查册中心（`cr.gov.hk`） | JobsDB HK、CTgoodjobs、LinkedIn；Glassdoor HK、OpenJobs |
| 中国台湾 | 商工登記公示資料查詢服務（`findbiz.nat.gov.tw`） | 104 人力銀行（`104.com.tw`）、1111、Yourator；面試趣、比薪水 |
| 印度 | MCA21（`mca.gov.in`）、GST 登记 | Naukri（`naukri.com`）、LinkedIn、Internshala；AmbitionBox、Glassdoor India |
| 巴西 | Receita Federal（CNPJ）、Juntas Comerciais | LinkedIn、Catho、Gupy；Glassdoor BR |
| 西班牙 | Registro Mercantil、InfoEmpresa | InfoJobs（`infojobs.net`）、LinkedIn；Glassdoor ES |
| 意大利 | Registro Imprese（`registroimprese.it`） | InfoJobs IT、LinkedIn；Glassdoor IT |
| 荷兰 | **KVK**（`kvk.nl`） | Indeed NL、LinkedIn、Magnet.me；Glassdoor NL |
| 瑞士 | **Zefix**（`zefix.ch`） | jobs.ch、LinkedIn；Glassdoor CH |
| 瑞典 | Bolagsverket | Arbetsförmedlingen Platsbanken、LinkedIn；Glassdoor SE |
| 阿联酋 | DED / 自由区注册机构 | LinkedIn、Bayt（`bayt.com`）、Naukrigulf；Glassdoor |
| 墨西哥 | SAT（RFC）| LinkedIn、OCC Mundial；Glassdoor MX |
| 越南 | 国家企业登记门户（`dangkykinhdoanh.gov.vn`） | TopCV、VietnamWorks、LinkedIn |
| 泰国 | 商业发展厅 DBD（`dbd.go.th`） | JobsDB TH、JobThai、LinkedIn |
| 印尼 | AHU（法律人权部） | Jobstreet ID、Kalibrr、LinkedIn |
| 马来西亚 | SSM（`ssm.com.my`） | Jobstreet MY、LinkedIn；Glassdoor MY |
| 菲律宾 | SEC（`sec.gov.ph`） | Jobstreet PH、Kalibrr、LinkedIn |

Tier 2 规则：**同样必须用当地官方登记源 + 当地招聘平台**，拿不到就按第三节写降级说明；语言无模板就照实写，不硬造。

---

## 六、当地语言关键词（搜不到时换语言再试一次）

| 国家 | 搜登记 / 工商 | 搜岗位 | 搜口碑 / 红旗 |
|---|---|---|---|
| 日本 | `「{名}」 法人番号` / `登記` | `「{名}」 採用 インターン` | `評判 残業` / `倒産` |
| 韩国 | `「{名}」 사업자등록번호` / `법인등기` | `「{名}」 채용 인턴` | `리뷰 연봉` / `폐업` |
| 俄罗斯 | `「{名}」 ИНН ОГРН` / `ЕГРЮЛ` | `「{名}」 вакансии стажировка` | `отзывы сотрудников` / `банкротство` |
| 法国 | `« {名} » SIREN` / `dirigeants` | `« {名} » recrutement stage` | `avis salariés` / `procédure collective` |
| 德国 | `"{名}" Handelsregister` / `HRB` | `"{名}" Stellenangebote Praktikum` | `Kununu Bewertung` / `Insolvenz` |
| 英国 / 美国 | `"{名}" Companies House` / `SEC EDGAR` | `"{名}" careers internship` | `Glassdoor` / `unpaid internship` |

---

## 七、报告语言怎么定（执行规则见 `SKILL.md` 原则 9）

| 用户情况 | 输出 |
|---|---|
| 中文提问，查中 / 外公司 | 中文报告（模板：`SKILL.md` 内嵌）；若公司所在国语言不是中文，**另加当地语言速览段**（10–15 行：结论 / 红旗 / 投递建议） |
| 英文提问 | 英文报告（`template-en.md`）；公司所在国语言不是英文 → 另加快照（同当地语言或英文，注明） |
| 用日 / 韩 / 法 / 俄 / 德文提问，或明确说「用当地语言写」 | 整篇用对应语言模板（`template-ja.md` 等） |
| 用户指定「中英双语 / 双语报告」 | 主体按提问语言，另一语言只给摘要（不整篇复制两份） |
| Tier 2 国家、且用户要当地语言全文 | 主报告用中 / 英 + 说明「暂无该国语言模板」 |
