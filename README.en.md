<div align="center">

<img width="100%" src="profile/banner-centered.svg" alt="DarkSwordman999 | Backend · Databases · Applied ML" />

![Build systems that make data useful. Design databases that hold up under load. Turn models into practical decisions.](profile/typing.svg)

**Vladislav · Python developer · Tula State University (IAMCS)**

[Русский](README.md) · **English**

</div>

<img width="100%" src="profile/divider.svg" alt="" />

<details>
<summary><strong><img src="profile/ui/bolt.svg" width="17" height="17" alt="" /> At a glance</strong></summary>

### <img src="profile/ui/backend.svg" width="17" height="17" alt="" /> I build systems that turn data into decisions

I'm Vladislav, an applied informatics student at Tula State University (IAMCS). My path into IT began with coursework and grew into an interest in building end-to-end applications, from databases and APIs to machine learning and user interfaces. I'm currently developing CreditDSS and FloraPlan as thesis projects while deepening my skills in backend engineering, data engineering and applied ML.

I care about turning ideas into working software with clear architecture, verifiable results and useful documentation.

#### <img src="profile/ui/search.svg" width="17" height="17" alt="" /> How to explore this profile

<img width="100%" src="profile/navigation-en.svg" alt="Navigation map: expand Data Science, Backend or Desktop, choose a project and open its README, code and demo." />

<img width="100%" src="https://darkswordman999.github.io/DarkSwordman999/profile/project-tree-en.svg" alt="Terminal-style map of profile sections and projects" />

Expand a section with its arrow, then click a project name for its README, code, metrics and demonstration. The tech stack and statistics are below. For quick search and filters, use the [interactive portfolio](https://darkswordman999.github.io/).

<details>
<summary><strong><img src="profile/ui/tools.svg" width="17" height="17" alt="" /> Tech stack and engineering map</strong></summary>

![Core technologies](profile/stack-en.svg)

![Engineering map](profile/skills-en.svg)

#### Skill connections

![Project and skill graph](https://darkswordman999.github.io/DarkSwordman999/profile/network-en.svg)

</details>

<img width="100%" src="profile/divider-sub.svg" alt="" />

<details>
<summary><strong><img src="profile/ui/chart.svg" width="17" height="17" alt="" /> GitHub statistics</strong></summary>

![GitHub statistics: contributions, current and longest streak, repositories and stars](https://darkswordman999.github.io/DarkSwordman999/profile/stats-en.svg)

[![Repository languages — click to see all](https://darkswordman999.github.io/DarkSwordman999/profile/languages-en.svg)](https://darkswordman999.github.io/DarkSwordman999/profile/languages-all-en.svg)

<details>
<summary>All repository languages</summary>

![All repository languages](https://darkswordman999.github.io/DarkSwordman999/profile/languages-all-en.svg)

</details>

### Contribution calendar

![Animated contribution calendar](https://darkswordman999.github.io/DarkSwordman999/profile/snake-en.svg)

</details>

</details>

<img width="100%" src="profile/divider.svg" alt="" />

<details>
<summary><strong><img src="profile/ui/certificate.svg" width="17" height="17" alt="" /> Certifications</strong></summary>

<table><tr><td width="240" align="center">
<a href="certificates/it-competence-postgresql.pdf"><img src="certificates/it-competence-postgresql.png" width="220" alt="Advanced PostgreSQL IT competency certificate"></a>
</td><td>

**PostgreSQL — advanced level**

National IT competency assessment system (Russian Ministry of Digital Development), PostgreSQL theory certification.

- Valid through **22 June 2027**
- [Original PDF](certificates/it-competence-postgresql.pdf)
- [Electronic signature](certificates/it-competence-postgresql.pdf.sig), signed 23 June 2026
- Verify the original PDF and signature with the [government signature verification service](https://e-trust.gosuslugi.ru/check/sign)
- [Checksums, signature information and all certificates](certificates/)

Database engineering projects: [SALES](https://github.com/DarkSwordman999/SALES), [TAXI-db](https://github.com/DarkSwordman999/TAXI-db), [VUZ-db](https://github.com/DarkSwordman999/VUZ-db).

</td></tr></table>
</details>

<img width="100%" src="profile/divider.svg" alt="" />

<details>
<summary><strong><img src="profile/ui/chart.svg" width="17" height="17" alt="" /> Data Science</strong></summary>

### ML-based decision support · thesis projects

Software engineering coursework: requirements and feasibility, specification (GOST 34.602-89), functional and object models (IDEF0, IDEF3, UML), project planning and initial model prototypes. Current research uses real public datasets with documented domain limitations.

| Project | Description | Stack |
|---|---|---|
| [CreditDSS](https://github.com/DarkSwordman999/credit-scoring-dss) | Credit applications, explainable 14-characteristic scorecard and underwriting. [Batch scoring](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/docs/PARALLEL_SCORING.md): 3,912 evaluations, zero errors. [pgvector/pg_trgm](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/research/retrieval/README.md): 90% Recall@10 on a separate documentation query set. [Reproducible validation and baselines](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/docs/VALIDATION_PLAN.md): bank validity unconfirmed. [Public read-only showcase](https://creditdss-demo.onrender.com). [Idempotency, role separation and safe exports](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/docs/DEFENSE_IN_DEPTH.md). [PD calibration, segments and overrides](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/docs/PD_MONITORING.md) · [audit hash chain](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/docs/LOGGING.md). [EL and concurrent queue](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/research/expected_loss/README.md) · [Model Card](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/MODEL_CARD.md). [Consistent scoring, historical revisions, affordability and recovery](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/docs/AUDIT_REMEDIATION_20261230.md). [Reporting on 100k test rows](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/docs/REPORT_SCALING.md): decisions 7.295 → 0.435 s. [Registry on 100k engineering-test applications](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/docs/benchmarks/CREDITDSS_REGISTRY_SCALE_20261230.md): p95 832 → 510 ms; [opt-in durable queue](https://github.com/DarkSwordman999/credit-scoring-dss/blob/main/docs/SCORING_DURABLE_QUEUE.md). | Python, FastAPI, PostgreSQL, pgvector, pg_trgm, React, TypeScript, Docker |
| [FloraPlan](https://github.com/DarkSwordman999/flower-demand-planning) | Demand forecasting and purchasing with inventory, shelf-life and package constraints. [Reusable process pool](https://github.com/DarkSwordman999/flower-demand-planning/blob/main/docs/WARM_FORECAST_POOL.md): 3.11× on repeated real-series forecasts. [Hybrid catalog retrieval](https://github.com/DarkSwordman999/flower-demand-planning/blob/main/research/retrieval/README.md): 69 observed flower categories, 100% Recall@10 on 10 controlled typo queries. Wholesale is not retail validation. [Demo](https://floraplan-demo.onrender.com). [Concurrent purchase and inventory safeguards](https://github.com/DarkSwordman999/flower-demand-planning/blob/main/docs/SECURITY_HARDENING.md). [Order economics and planning quality](https://github.com/DarkSwordman999/flower-demand-planning/blob/main/docs/PLANNING_QUALITY.md). [Supplier order optimization](https://github.com/DarkSwordman999/flower-demand-planning/blob/main/research/docs/SUPPLIER_OPTIMIZATION.md) · [C++17 core, 8.62–11.40× (technical benchmark)](https://github.com/DarkSwordman999/flower-demand-planning/blob/main/research/docs/SUPPLIER_NATIVE.md) · [Quantiles and intermittent demand (external benchmark)](https://github.com/DarkSwordman999/flower-demand-planning/blob/main/research/docs/ML_QUANTILE_INTERMITTENT.md) · [Model Card](https://github.com/DarkSwordman999/flower-demand-planning/blob/main/MODEL_CARD.md). | Python, FastAPI, statsmodels, PostgreSQL, pgvector, pg_trgm, React, TypeScript, Docker |

### Data analysis and applied ML

| Project | Description | Stack |
|---|---|---|
| [socioeconomic-factors-analysis](https://github.com/DarkSwordman999/socioeconomic-factors-analysis) | Reproducible Rosstat panel study: 82 regions, 2000–2023, 1,940 observations and 12 indicators. Fixed-effects regressions and robustness checks associate a 1% increase in real income with a 1.18% lower poverty rate, not a causal claim. [Multivariate analysis](https://github.com/DarkSwordman999/socioeconomic-factors-analysis/tree/main/results/multivariate): Varimax and parallel analysis, leave-one-region-out LDA/QDA (40/82 and 38/82 correct), canonical correlations, MANOVA, MDS and Shepard plot. Interactive Streamlit views, [research report](https://github.com/DarkSwordman999/socioeconomic-factors-analysis/blob/main/results/REPORT.md), tests and Docker deployment. | Python, pandas, statsmodels, scikit-learn, Streamlit, Docker |
| [MathBridge](https://github.com/DarkSwordman999/md2docx-math) | Open-source contribution: upstream fix for text loss after a display equation ([PR #1](https://github.com/advancehs/md2docx-math/pull/1)); independent Markdown and screenshot OCR to editable Word. 97.78% classifier recall on 2,300 CROHME test formulas, local ONNX OCR, verified Word 16. [Metrics](https://github.com/DarkSwordman999/md2docx-math/blob/main/docs/ML.md). | Python, PySide6, ONNX, scikit-learn, OOXML |

### Language models

| Project | Description | Stack |
|---|---|---|
| [visual-prolog-llm](https://github.com/DarkSwordman999/visual-prolog-llm) | Visual Prolog code-generation research: six-source corpus, Qwen2.5-Coder-1.5B LoRA and benchmark. [Hybrid Qdrant retrieval](https://github.com/DarkSwordman999/visual-prolog-llm/blob/master/docs/RETRIEVAL.md): 73% Recall@10 on a new set of 100 queries. RAG generation and 7B training await GPU and compiler evaluation. | Python, PyTorch, Unsloth, Qdrant, FastEmbed, LoRA / QLoRA, Google Colab |

<img width="100%" src="profile/divider-sub.svg" alt="" />

<details>
<summary><strong><img src="profile/ui/enterprise.svg" width="17" height="17" alt="" /> Enterprise ML and application architecture</strong></summary>

| Project | Description | Stack |
|---|---|---|
| [1c-enterprise-ml](https://github.com/DarkSwordman999/1c-enterprise-ml) | Customer churn prediction in 1C:Trade Management. Logistic regression implemented in BSL without an external ML service. On Online Retail II, selection of 10% of customers identified 634 churn cases versus 605 using recency ranking. [Load test](https://github.com/DarkSwordman999/1c-enterprise-ml/blob/main/docs/release-v1.1.md): 500,000 predictions in 186.65 seconds in a file-based database. | 1C:Enterprise 8.5, BSL, DCS, RLS, GitHub Actions |

</details>

</details>

<img width="100%" src="profile/divider.svg" alt="" />

<details>
<summary><strong><img src="profile/ui/backend.svg" width="17" height="17" alt="" /> Backend and databases</strong></summary>

### Yandex Practicum projects

| Project | Description | Stack |
|---|---|---|
| [kittygram-final-ad](https://github.com/DarkSwordman999/kittygram-final-ad) | Cat photo album with frontend and REST API | Django, React, Docker |
| [api-final-yatube-ad](https://github.com/DarkSwordman999/api-final-yatube-ad) | Social API: posts, comments, groups, subscriptions and JWT | Django REST Framework, SimpleJWT |
| [Snake RL Lab](https://github.com/DarkSwordman999/the_snake) | Independent RL extension of the coursework game: Double DQN and Q-learning, three seeds, held-out benchmarks and zero-shot transfer. DQN averages 41.26 apples vs 24.79 for greedy; BFS scores higher. [Protocol and demo](https://github.com/DarkSwordman999/the_snake/blob/main/docs/rl/EXPERIMENT.md). | Python, NumPy, Pygame, RL, GitHub Actions |

### Database engineering

| Project | Description | Stack |
|---|---|---|
| [SALES](https://github.com/DarkSwordman999/SALES) | Retail storage engineering: transactional PostgreSQL checkout, CDC and ClickHouse analytical views, query routing and Redis cache; SQL Server migration. Synchronous Patroni cluster, redundant APIs, encrypted WAL recovery on two CI machines. [Measured load](https://github.com/DarkSwordman999/SALES/blob/main/storage/docs/soak-results.md): 141,528 committed sales in 30 mins with zero errors, 8,215 validated queries over two million rows in 15 mins; [recovery rehearsal](https://github.com/DarkSwordman999/SALES/tree/main/storage/geo) in 25–27 seconds. [SQL query and role safeguards](https://github.com/DarkSwordman999/SALES/blob/main/storage/docs/security-review.md). | PostgreSQL, ClickHouse, Redis, SQL Server, FastAPI, Patroni, etcd, HAProxy, Docker, PL/pgSQL, T-SQL, C |
| [VUZ-db](https://github.com/DarkSwordman999/VUZ-db) | OULAD: 32,593 enrollments, 10.7 million activity records, transactional incremental import and verified SQL reports. [Concurrent reports](https://github.com/DarkSwordman999/VUZ-db/blob/main/docs/PARALLEL_REPORTS.md): 1.85×. [FTS, pgvector, pg_trgm](https://github.com/DarkSwordman999/VUZ-db/blob/main/docs/SEARCH.md): 92.5% Recall@10 on 20 documentation queries. Desktop CSV export. [Read-only report roles and CSV safeguards](https://github.com/DarkSwordman999/VUZ-db/blob/main/docs/SECURITY.md). | PostgreSQL, SQL, pgvector, pg_trgm, Python, Tkinter, GitHub Actions |
| [TAXI-db](https://github.com/DarkSwordman999/TAXI-db) | 852,000 public Chicago rides, SQL analytics and GUI. [C++17 concurrent ETL preflight](https://github.com/DarkSwordman999/TAXI-db/blob/main/docs/ETL_PARALLEL.md): 11.05× with four threads and identical results. [B-tree/BRIN benchmark](https://github.com/DarkSwordman999/TAXI-db/blob/main/docs/benchmark-date-index.md#b-tree-и-brin-на-актуальном-наборе): 52.108 → 0.422 ms for B-tree. [Safe SQL parameters and exports](https://github.com/DarkSwordman999/TAXI-db/blob/main/SECURITY.md). | PostgreSQL, PL/pgSQL, Python, C++17, GitHub Actions |

### Python course taught by an industry practitioner

Instructor Alexey Tsymlov ([@Tsymlov](https://github.com/Tsymlov)), former leader in Sberbank's experimental ML systems department and commercial software engineer since 2006.

| Lab | Repository | Work |
|---|---|---|
| 6 | [lab6_Web](https://github.com/DarkSwordman999/lab6_Web) | Task API, Jinja2 pages, registration, login and signed tokens; 37 tests |
| 7 | [lab7_Databases](https://github.com/DarkSwordman999/lab7_Databases) | Student/course/grade database, JOIN reports, ORM and four migrations; 32 tests |
| 8 | [lab8_Ecosystem](https://github.com/DarkSwordman999/lab8_Ecosystem) | Booktracker with Open Library ISBN lookups, MVC, services and repository pattern; 44 tests |

Labs 1–5 were removed from the public list because of their limited practical value.

</details>

<img width="100%" src="profile/divider.svg" alt="" />

<details>
<summary><strong><img src="profile/ui/desktop.svg" width="17" height="17" alt="" /> Native desktop software</strong></summary>

Two native applications use **C++17 and Windows API (Win32)** directly; QuotaDeck is a separate Python/Qt developer tool.

| Project | Description | Stack |
|---|---|---|
| [Restaurant Order System](https://github.com/DarkSwordman999/restaurant-order-system) | Waiter and kitchen interface from table to service. PostgreSQL restores orders after restart, preserves original prices and records revenue once. Verified with two concurrent sessions. | Windows API, C++17, PostgreSQL, libpq |
| [DocStorage](https://github.com/DarkSwordman999/construction-doc-storage) | Native FHWA drawing catalog, SQLite and typo-tolerant trigram search. On a functional test collection of 10,000 synthetic cards, search took 51 ms and median edit save time decreased from 889 to 73 ms across seven runs. | Unicode Windows API, C++17, SQLite |
| [QuotaDeck](https://github.com/DarkSwordman999/quotadeck) | Local desktop overlay and dashboard for Codex, Claude Code and Free Claude Code quotas, with a searchable model catalog. Actual remaining/total counts and percentages when reported, measurement time, explicit states and a manual check button; passive FCC observation without extra requests, Windows Credential Manager. 41 automated tests, Windows/Linux CI and [Windows releases](https://github.com/DarkSwordman999/quotadeck/releases). | Python, PySide6, JSON-RPC, HTTP API, Windows Credential Manager |

</details>
