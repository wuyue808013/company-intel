# English output template（Mode A · single-company report）

> Use this exact section skeleton when the user writes in English. Field meanings mirror the Chinese template in `SKILL.md`. Keep every source/date annotation. Section headings are fixed so `scripts/scorecard.py` can grade the report.

```
# [Company Legal Name] · Company Intelligence Report

> Retrieved: YYYY-MM-DD | Main sources: Companies House / SEC EDGAR / state registry / local job board / local review site
> Verdict: A Trustworthy / B Mostly trustworthy / C Questionable / D High risk (score xx/100)
> Data confidence: High / Medium / Low
> User background: freshman / target role: embedded internship (only necessary context; never a real name)

## 0. Bottom line
- What kind of company this is: ...
- Should you apply: ...
- 1–3 things to watch: ...

## Local Sources Check
> State explicitly whether local official sources were actually retrieved. If not, give the reason and the impact on the verdict (see `references/countries.md` §3).

| Local source | Status | Explanation (what was obtained / why not / replacement) |
|---|---|---|
| Companies House / state registry / local registry | Obtained / Partial / Not obtained | ... |
| Local regulator / exchange filing (SEC EDGAR, EDINET, DART …) | Obtained / Partial / Not obtained | ... |
| Local job board / official careers page | Obtained / Partial / Not obtained | ... |
| Local review / salary site (Glassdoor, OpenWork, Kununu …) | Obtained / Partial / Not obtained | ... |

## 1. Business Registration
| Field | Value | Source |
|------|------|------|
| Company name (legal) | | |
| Former name / trading name | | |
| Founded | | |
| Registered capital / shares | (US: "N/A — Delaware C-Corp, x authorized shares"; UK: issued share capital) | |
| Public? | (No / NASDAQ: XYZ / NYSE: XYZ / LSE: XYZ) | |
| Legal representative / officer | (US/UK have no "legal representative": use CEO or authorized officer) | |
| CEO / Chair | | |
| Address | registered: ... / office: ... | |
| Headcount | (10-K "Employees" / LinkedIn range / Companies House) | |

## 2. Credibility Check
> Every observation must cite a source in the cell or right after it; no source → write "Not found".

| Dimension | Observation | Score |
|---|---|---|
| Registration consistency (15) | | |
| Operating evidence / headcount (20) | | |
| Recruiting entity consistency (15) | | |
| Legal & regulatory (15) | | |
| Reputation & sentiment (20) | | |
| Funding / backing (15) | | |
| **Total / Grade** | | **xx/100 — A/B/C/D** |

**Red flags** (cite the source for each hit):
- ...

**Worth double-checking**:
- ...

## 3. Funding
- Current stage: ... (last round YYYY-MM, investors: ...; source)

## 4. Ownership
- Subsidiaries / controlled entities: ...
- Shareholders / investors: ...

## 5. Open Roles
> Window: last 1–3 months; sources: ...; all three categories are required; every role needs "Posted" and "Eligibility".

### Campus (new grad)
- Role: location / salary / degree / Posted: ... / Source: ... — responsibilities + requirements + Eligibility: ...

### Internship
- Role: ...

### Full-time (key roles)
- Role: ... (for student users include 1–2 representative roles and mark "requires X years — not for new grads")

## 6. Interview Questions
- General (≥3): ...
- Role-specific: ...

## 7. Working Hours & Benefits
- Working hours: ...
- Benefits: ...

## 8. (Optional) Your Match / Resume Advice
- ...

## Disclaimer
Public-source research; data may be outdated; registration facts follow the official registry (state Secretary of State / SEC EDGAR / Companies House / OpenCorporates); pay and offers follow the actual contract. The verdict is an inference from public information, not a legal judgment about the company.
```

## Hard rules (same as Chinese template)

1. **Language mirrors the user**: English question → English report; Chinese question → Chinese report. If the user asks for the local language, switch to the country template (ja / ko / fr / ru / de — see `countries.md` §7). For Tier-2 countries without a local template, keep the main report in the user's language and state "no local-language template available".
2. **Local sources first**: use the local official registry, local regulator / exchange, local job boards and local review sites listed in `references/countries.md`. International aggregators (OpenCorporates, LinkedIn, Glassdoor global) are supplements only — never the sole basis for an A/B verdict. If a local source cannot be retrieved, say so in **Local Sources Check** with the reason and downgrade data confidence (never "High").
3. **Every number / URL / posting ID must come from the actual search results.** If not verifiable, write only "site name + title" and mark "source not verified". Never guess links or IDs.
4. **Dates**: `YYYY-MM-DD`; if the page only shows month → `YYYY-MM`; if a job has no date → `Posted: not stated (open as of YYYY-MM-DD)`.
5. **Three job categories must all appear** (Campus / Internship / Full-time). If a category truly has nothing, write "No recent roles found (checked: ...)".
6. **Every role needs Eligibility** (year in school / degree / work authorization or visa sponsorship / years of experience). "Not suitable for you" is still an answer.
7. **General interview questions ≥ 3** even when sample is thin.
8. **No real user names**; use "you" / "the user".
9. `scripts/scorecard.py` recognises this structure and grades it (same 0–100 scale, pass ≥ 70).
