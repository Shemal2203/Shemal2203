<p align="center">
  <img src="./shemal_dave_ai_analytics_leadership.png" alt="Shemal Dave, PhD — Business Intelligence &amp; Analytics Leader. Applied AI, Data Strategy and Predictive Analytics." width="100%" />
</p>

<p align="center">
  <a href="https://shemal2203.github.io/"><img alt="Interactive Suite Hub" src="https://img.shields.io/badge/Interactive%20Suite%20Hub-6%20Live%20Labs-38D39F?style=for-the-badge" /></a>
  <a href="https://dr-danalytics.com/demo"><img alt="Live Nucleus Demo" src="https://img.shields.io/badge/Live%20Nucleus%20Demo-E5B45B?style=for-the-badge&amp;logo=fastapi&amp;logoColor=0B1628" /></a>
  <a href="https://dr-danalytics.com/"><img alt="Dr.D-Analytics Services" src="https://img.shields.io/badge/Dr.D--Analytics%20Services-176A73?style=for-the-badge&amp;logo=readthedocs&amp;logoColor=white" /></a>
  <a href="https://dr-danalytics.com/intelligence"><img alt="Dr.D Intelligence" src="https://img.shields.io/badge/Dr.D%20Intelligence-14263D?style=for-the-badge&amp;logo=googlescholar&amp;logoColor=white" /></a>
  <a href="https://shemalbi.com/"><img alt="Personal Portfolio" src="https://img.shields.io/badge/Personal%20Portfolio-1F3A5F?style=for-the-badge&amp;logo=googlechrome&amp;logoColor=white" /></a>
  <a href="mailto:shemal@dr-danalytics.com"><img alt="Email Shemal" src="https://img.shields.io/badge/shemal%40dr--danalytics.com-24292F?style=for-the-badge&amp;logo=gmail&amp;logoColor=white" /></a>
</p>

## Statistics First. Software Second. One Version of the Truth.

I'm **Dr. Shemal Dave, PhD, PMP** — **Head of Business Intelligence & Analytics** at **Pong Game Studios** and **Founder of [Dr.D-Analytics Services](https://dr-danalytics.com/)**, creator of the **[Nucleus](https://dr-danalytics.com/platform)** analytics platform and author of **[Dr.D Intelligence](https://dr-danalytics.com/intelligence)**.

My background combines five years of academic experimental-design consulting (PhD in Taguchi-method optimization) with over five years leading enterprise BI, predictive modeling, and applied AI engineering in production — building governed SQL metric layers, multi-site forecasting pipelines, and audited MCP servers that connect LLMs directly to enterprise data estates without definition drift.

| Production Scale | Commercial Lift | Operational Leverage | Credentials & IP |
| :--- | :--- | :--- | :--- |
| **500+ Locations** · **$800M+** annual bet volume | **+19% GGR lift** from data-driven economy tuning | **~20 analyst hrs/wk** reclaimed via governed AI & BI | **PhD** (Taguchi DOE) · **PMP** (2024) · **Patent #396605** |

---

## How I Architect Analytics Systems (The Nucleus Pattern)

> **Core Governance Rule:** *No metric is ever computed in application code. Every KPI formula lives once in SQL views — executive dashboards and AI assistants read the exact same definitions.*

```mermaid
flowchart LR
    SRC["Source Systems<br/>(SQL Server · Oracle · ERP · Jira)"] -->|"Incremental Self-Healing ETL"| WH[("Governed Warehouse<br/>& Canonical SQL Metric Layer")]
    WH -->|"Sub-Second Star Schema"| BI["Executive BI Portal<br/>(Power BI · Fabric · 14 Boardroom Screens)"]
    WH -->|"DB-Enforced RLS + PRAGMA query_only"| MCP["Audited MCP & AI Answer Layer<br/>(Claude Tools · Row Caps · SQL Audit Log)"]
```

---

## Flagship Open-Source Engineering

Six standalone, zero-dependency Python 3.12 repositories implementing the core statistical and architectural pillars behind my production work — each verified with unit tests (**105/105 passing**), GitHub Actions CI, and a **live zero-backend interactive browser simulator** linked from the unified [**`shemal2203.github.io`**](https://shemal2203.github.io/) hub (`01 Govern → 02 Forecast → 03 Experiment → 04 Attribute → 05 Simulate → 06 Retain`):

| Repository & Live Lab | Problem Solved & Architecture | Verified Benchmark & Tests | CI |
| :--- | :--- | :--- | :---: |
| [**`nucleus-governed-mcp`**](https://github.com/Shemal2203/nucleus-governed-mcp) · [Live Web Lab](https://shemal2203.github.io/nucleus-governed-mcp/) | Canonical SQL semantic views + JSON-RPC 2.0 MCP stdio server with DB-level RBAC row-level security, read-only SQL allowlist, timeouts & audit ledger | `14,976` fact rows (`$1.15B` handle), blocks DDL/`sqlite_master`/`OR 1=1` bypasses · **19/19 tests** | [![CI](https://github.com/Shemal2203/nucleus-governed-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/Shemal2203/nucleus-governed-mcp/actions/workflows/ci.yml) |
| [**`multisite-holtwinters-anomaly`**](https://github.com/Shemal2203/multisite-holtwinters-anomaly) · [Live Web Lab](https://shemal2203.github.io/multisite-holtwinters-anomaly/) | Additive & multiplicative damped Holt-Winters with expanding-window CV, 80%/95% bands & composite severity scoring (`Network → Region → Location`) | **1.91%** clean holdout WAPE vs **9.76%** Seasonal Naive across `30` sites (`30/30` beat baseline) · **16/16 tests** | [![CI](https://github.com/Shemal2203/multisite-holtwinters-anomaly/actions/workflows/ci.yml/badge.svg)](https://github.com/Shemal2203/multisite-holtwinters-anomaly/actions/workflows/ci.yml) |
| [**`taguchi-doe-optimizer`**](https://github.com/Shemal2203/taguchi-doe-optimizer) · [Live Web Lab](https://shemal2203.github.io/taguchi-doe-optimizer/) | Orthogonally verified `L4`/`L8`/`L9`/`L16`/`L18` experimental designs, all 3 Signal-to-Noise objectives, ANOVA contribution with error pooling & confirmation | `L9` promo study replaces `81` trials with `9` (**-88.9% test cost**), **+1.58 dB** gain · **18/18 tests** | [![CI](https://github.com/Shemal2203/taguchi-doe-optimizer/actions/workflows/ci.yml/badge.svg)](https://github.com/Shemal2203/taguchi-doe-optimizer/actions/workflows/ci.yml) |
| [**`capital-attribution-lab`**](https://github.com/Shemal2203/capital-attribution-lab) · [Live Web Lab](https://shemal2203.github.io/capital-attribution-lab/) | Two-way fixed-effects solver separating product quality from zone placement, 45% displacement netting & 6-Rung Proof Ladder (`Series 02` model) | `r = 0.9999` effect recovery; **+451.2% ROI** vs **-36.4%** Naive Bottom-10% (**$205,632** capex saved) · **16/16 tests** | [![CI](https://github.com/Shemal2203/capital-attribution-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/Shemal2203/capital-attribution-lab/actions/workflows/ci.yml) |
| [**`igaming-economy-simulator`**](https://github.com/Shemal2203/igaming-economy-simulator) · [Live Web Lab](https://shemal2203.github.io/igaming-economy-simulator/) | Monte Carlo paytable RTP/Hold/VI decomposition, 100k-spin CLT convergence funnel, player wallet survival & 30-day promotional reinvestment NGR optimizer | `7.49%` empirical vs `7.60%` theo hold; Tuned Hybrid @ `12%` promo yields **+21.6%** vs Core Video (**+110.8%** vs High-Vol) Cash NGR · **18/18 tests** | [![CI](https://github.com/Shemal2203/igaming-economy-simulator/actions/workflows/ci.yml/badge.svg)](https://github.com/Shemal2203/igaming-economy-simulator/actions/workflows/ci.yml) |
| [**`player-survival-ltv-lab`**](https://github.com/Shemal2203/player-survival-ltv-lab) · [Live Web Lab](https://shemal2203.github.io/player-survival-ltv-lab/) | Kaplan-Meier survival curves + Greenwood 95% bounds, Mantel-Cox log-rank tests, Cox PH Newton-Raphson MLE & 180-day Cash LTV uplift targeting | Cox `C = 0.7698`, Log-Rank $\chi^2 = 339.3$; **+1,564.4% ROI** vs **+38.4%** Blanket Top-Risk (**+$117.3k** net LTV) · **18/18 tests** | [![CI](https://github.com/Shemal2203/player-survival-ltv-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/Shemal2203/player-survival-ltv-lab/actions/workflows/ci.yml) |

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://shemal2203.github.io/nucleus-governed-mcp/">
        <img src="./assets/nucleus_mcp_preview.svg" alt="Nucleus Governed Semantic Layer and Audited MCP Summary" width="100%" />
      </a>
      <br />
      <a href="https://shemal2203.github.io/nucleus-governed-mcp/"><img alt="Launch Governed MCP Sandbox" src="https://img.shields.io/badge/01%20Launch%20Interactive%20Lab-%E2%86%92%20nucleus--governed--mcp-38D39F?style=flat-square" /></a>
    </td>
    <td width="50%" align="center">
      <a href="https://shemal2203.github.io/multisite-holtwinters-anomaly/">
        <img src="./assets/holtwinters_anomaly_preview.svg" alt="Multi-Site Holt-Winters Forecast and Severity-Ranked Anomaly Queue" width="100%" />
      </a>
      <br />
      <a href="https://shemal2203.github.io/multisite-holtwinters-anomaly/"><img alt="Launch Holt-Winters Command Center" src="https://img.shields.io/badge/02%20Launch%20Interactive%20Lab-%E2%86%92%20multisite--holtwinters--anomaly-22C1C3?style=flat-square" /></a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="https://shemal2203.github.io/taguchi-doe-optimizer/">
        <img src="./assets/taguchi_doe_preview.svg" alt="Taguchi L9 Main Effects Signal-to-Noise and ANOVA Contribution" width="100%" />
      </a>
      <br />
      <a href="https://shemal2203.github.io/taguchi-doe-optimizer/"><img alt="Launch Taguchi DOE Optimizer" src="https://img.shields.io/badge/03%20Launch%20Interactive%20Lab-%E2%86%92%20taguchi--doe--optimizer-E5B45B?style=flat-square" /></a>
    </td>
    <td width="50%" align="center">
      <a href="https://shemal2203.github.io/capital-attribution-lab/">
        <img src="./assets/capital_attribution_preview.svg" alt="Two-Way Fixed-Effects Attribution Matrix and Capital ROI Comparison" width="100%" />
      </a>
      <br />
      <a href="https://shemal2203.github.io/capital-attribution-lab/"><img alt="Launch Capital Attribution Lab" src="https://img.shields.io/badge/04%20Launch%20Interactive%20Lab-%E2%86%92%20capital--attribution--lab-38D39F?style=flat-square" /></a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="https://shemal2203.github.io/igaming-economy-simulator/">
        <img src="./assets/igaming_economy_preview.svg" alt="iGaming Economy Hold Convergence and 30-Day Cohort NGR Optimization" width="100%" />
      </a>
      <br />
      <a href="https://shemal2203.github.io/igaming-economy-simulator/"><img alt="Launch iGaming Economy Simulator" src="https://img.shields.io/badge/05%20Launch%20Interactive%20Lab-%E2%86%92%20igaming--economy--simulator-38D39F?style=flat-square" /></a>
    </td>
    <td width="50%" align="center">
      <a href="https://shemal2203.github.io/player-survival-ltv-lab/">
        <img src="./assets/survival_ltv_preview.svg" alt="Player Survival Curves and Uplift-Gated LTV Retention Frontier" width="100%" />
      </a>
      <br />
      <a href="https://shemal2203.github.io/player-survival-ltv-lab/"><img alt="Launch Player Survival LTV Lab" src="https://img.shields.io/badge/06%20Launch%20Interactive%20Lab-%E2%86%92%20player--survival--ltv--lab-E5B45B?style=flat-square" /></a>
    </td>
  </tr>
</table>

---

## Published Industry Research — Dr.D Intelligence

- **[Industry Series 02: Every Machine Must Earn Its Place](https://dr-danalytics.com/intelligence/every-machine-must-earn-its-place)** *(August 2026 · 16 chapters, 36 pages)* — Sets out why *"the bottom 10% is not a replacement list"*, how to separate product effects from location effects before spending capital, why low-title/low-location units are confounded until tested, and why capital must be authorized on **incremental floor contribution net of displacement**.
- **Industry Series 01: State of Slots 2026** — Empirical market benchmark framing unit replacement vs. expansion economics.

```mermaid
flowchart LR
    S1["01. MEASURE"] --> S2["02. NORMALIZE"] --> S3["03. DIAGNOSE"] --> S4["04. ATTRIBUTE"] --> S5["05. SIMULATE"] --> S6["06. DECIDE"] --> S7["07. TEST"] --> S8["08. MEASURE AGAIN"]
```

---

## Leadership Track Record

| Period | Organization & Role | Key Architecture & Measurable Impact |
| :--- | :--- | :--- |
| **Jun 2024 – Present** | **Pong Game Studios** · *Head of Business Intelligence & Analytics* | Leads BI across **500+ land-based locations** and **$800M+ annual iGaming bet volume**; delivered **+19% GGR lift**, built the ensemble forecasting pipeline, and engineered the **MCP server estate wiring Claude into SQL Server, Oracle, and Jira** behind **Nucleus**. |
| **2026 – Present** | **Dr.D-Analytics Services** · *Founder & Principal Architect* | Built the governed [**Nucleus**](https://dr-danalytics.com/demo) analytics umbrella (single SQL metric layer, 14 executive screens, Holt-Winters anomaly alerts, audited plain-English AI) and authors **[Dr.D Intelligence](https://dr-danalytics.com/intelligence)**. |
| **Oct 2022 – May 2024** | **Camden Door Controls** · *Technical Writer — Product Data & Reporting* | Independently built executive sales, quality, and barcode-fed live Power BI inventory dashboards; lifted quarterly revenue **+14%** and saved **~10 hrs/week** via Excel/VBA automation. |
| **Aug 2020 – Jun 2022** | **Barnes & Noble Education (Bartleby)** · *Lead SME — Operations & BI Lead* | Scaled Bartleby Live Chat operations from **30 → 1,000+ daily student sessions**, built the operating KPI framework, and presented weekly Power BI reviews to US finance & executive leadership. |
| **Sep 2014 – Oct 2019** | **Marwadi University** · *Assistant Professor & Statistical Consultant* | Taught engineering coursework and consulted for 5 years on **Taguchi experimental design**, regression modeling, and optimization. |

---

## Technical & Statistical Stack

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-306998?style=flat-square&amp;logo=python&amp;logoColor=white" />
  <img alt="SQL Server & Oracle" src="https://img.shields.io/badge/SQL%20Server%20%2F%20Oracle-C74634?style=flat-square" />
  <img alt="Microsoft Fabric" src="https://img.shields.io/badge/Microsoft%20Fabric-117865?style=flat-square" />
  <img alt="Power BI" src="https://img.shields.io/badge/Power%20BI%20(DAX%20%C2%B7%20Copilot)-F2C811?style=flat-square&amp;logoColor=black" />
  <img alt="Tableau" src="https://img.shields.io/badge/Tableau-1F4E79?style=flat-square" />
  <img alt="MCP & Claude" src="https://img.shields.io/badge/MCP%20Servers%20%C2%B7%20Claude-E5B45B?style=flat-square&amp;logoColor=0B1628" />
  <img alt="DuckDB & SQLite" src="https://img.shields.io/badge/DuckDB%20%C2%B7%20SQLite-24292F?style=flat-square" />
  <img alt="R" src="https://img.shields.io/badge/R-276DC3?style=flat-square&amp;logo=r&amp;logoColor=white" />
</p>

| Pillar | Capabilities in Production |
| :--- | :--- |
| **BI & Semantic Platforms** | Power BI (DAX, Copilot), Microsoft Fabric, Tableau, SSRS, governed star-schema semantic layers, executive KPI frameworks |
| **Applied AI & MCP Engineering** | Production MCP servers (Python / JavaScript), Claude tool wiring (SQL Server, Oracle, Jira), read-only RBAC SQL agents, audited LLM query pipelines |
| **Data Engineering** | SQL Server, Oracle, PostgreSQL, DuckDB, SQLite, incremental self-healing ETL, metric governance, automated Excel/VBA & Python workflows |
| **Statistical & Decision Science** | Taguchi Orthogonal Arrays (`L4`–`L18`) & ANOVA, Holt-Winters & ensemble forecasting, severity-ranked anomaly detection, two-way fixed-effects causal attribution, cannibalization modeling, K-Means clustering, multiple regression |

---

## Credentials, Research & Intellectual Property

- **PhD in Civil Engineering** — Marwadi University *(Experimental research & Taguchi-method statistical optimization)*
- **Master's in Structural Engineering**
- **Project Management Professional (PMP)** — Project Management Institute, 2024
- **Granted Patent** — **Indian Patent No. 396605**

---

## Connect

Based in the **Greater Toronto Area, Canada** — building governed analytics systems, predictive models, and applied AI tools that help operators move from raw records to defensible capital decisions.

- **Try Nucleus Live:** [dr-danalytics.com/demo](https://dr-danalytics.com/demo)
- **Advisory & Platform:** [dr-danalytics.com](https://dr-danalytics.com/)
- **Research:** [Dr.D Intelligence](https://dr-danalytics.com/intelligence)
- **Portfolio:** [shemalbi.com](https://shemalbi.com/) · **Direct:** [shemal@dr-danalytics.com](mailto:shemal@dr-danalytics.com)

---

<p align="center"><em>Definitions drift the moment they leave SQL. Good analytics starts with a decision — and ends with one governed number.</em></p>
