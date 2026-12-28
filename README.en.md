<div align="center">

# Hi, I'm Vladislav 👋

[Русский](README.md) · **English**

![Animated introduction: from data to working systems](profile/typing-en.gif)

**Python developer · databases · machine learning**

Student at Tula State University (Institute of Applied Mathematics and Computer Science). I build backend applications with FastAPI and Django, React + TypeScript interfaces, and PostgreSQL/MS SQL Server databases. My thesis projects explore machine-learning decision support systems, and I also fine-tune language models.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?logo=sqlalchemy&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![statsmodels](https://img.shields.io/badge/statsmodels-4051B5)
<br>
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?logo=postgresql&logoColor=white)
![MS SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?logo=microsoftsqlserver&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?logo=cplusplus&logoColor=white)
![C#](https://img.shields.io/badge/C%23-512BD4?logo=dotnet&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?logo=playwright&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)

</div>

---

## 🧭 Areas I am developing

```mermaid
mindmap
  root((Software Engineering))
    Backend
      Python
      FastAPI / Django
      REST APIs
    Data Engineering
      PostgreSQL
      MS SQL Server
      ETL and SQL analytics
    Applied ML
      Credit risk
      Demand forecasting
      LLM / LoRA
    Desktop
      C++17
      WinAPI
      SQLite
    Integration
      1C Enterprise
      ERP
      Decision support
    Infrastructure
      Docker
      Git
      CI/CD and tests
```

## 📊 GitHub statistics

<div align="center">

<img width="48%" src="profile/stats-en.svg" alt="Repositories, followers, stars, contributions and streaks" />
<img width="48%" src="profile/languages-en.svg" alt="Code language shares across public non-fork repositories" />

</div>

## 📈 Contribution activity & snake

![Public contribution calendar for 365 days](profile/activity-en.svg)

![Red contribution snake on the real GitHub calendar](profile/contribution-snake.gif)

A dated snapshot of public GitHub data: [methodology and refresh](profile/) · [live GitHub profile](https://github.com/DarkSwordman999).

---

<details>
<summary><strong>⚡ At a glance</strong></summary>

- 🏦 **CreditDSS** — decision-support workflow for credit applications, with an expert scorecard and risk factors.
- 🌷 **FloraPlan** — 14-day demand forecasts, purchase recommendations and recommendations for flowers approaching their sell-by dates.
- 🎓 **VUZ-db** — real anonymized Open University data: 10.7 million activity records, PostgreSQL cohort reports, desktop GUI and tested CSV exports.
- 🚕 **TAXI-db** — analytics on 730,000 Chicago taxi rides; a date index sped up a daily aggregate query [about 176×](https://github.com/DarkSwordman999/TAXI-db/blob/main/docs/benchmark-date-index.md).
- 🤖 **LLM fine-tuning** — Visual Prolog dataset from six sources and a LoRA adapter for Qwen2.5-Coder.
- 📜 **Advanced PostgreSQL certification** from the Russian national IT competency assessment system, valid until 22 June 2027.
- 🎓 Two thesis-related ML decision-support projects: requirements, specification, architecture, model prototypes and validation.
- 📊 **Russian regional data analysis** — 82 regions in 2000–2023. The estimated relationship between real income and poverty remains when each region is omitted in turn.
- 🏦 Python course taught by an industry practitioner: FastAPI, SQLAlchemy + Alembic, MVC + Repository, tests and CI.
- 💻 Two native Win32/C++17 applications, plus backend projects and SQL database engineering.

</details>

<details>
<summary><strong>📜 Certifications</strong></summary>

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

<details open>
<summary><strong>📊 Data Science</strong></summary>

### ML-based decision support · thesis projects

Software engineering coursework: requirements and feasibility, specification (GOST 34.602-89), functional and object models (IDEF0, IDEF3, UML), project planning and initial model prototypes. Current research uses real public datasets with documented domain limitations.

| Project | Description | Stack |
|---|---|---|
| [CreditDSS](https://github.com/DarkSwordman999/credit-scoring-dss) | Credit application workflow from credit-history assessment to committee decision. An expert scorecard uses 14 characteristics and explains factors; several model families have been compared. [Live demo](https://creditdss-demo.onrender.com). | Python, FastAPI, PostgreSQL, React, TypeScript, Docker |
| [FloraPlan](https://github.com/DarkSwordman999/flower-demand-planning) | Store-level forecasting and purchase planning with stock, shelf-life and package-size constraints. In an 84-day test simulation of one product at one location, shortages decreased from 41 to 36 units. [Live demo](https://floraplan-demo.onrender.com). | Python, FastAPI, statsmodels, PostgreSQL, React, TypeScript, Docker |

### Data analysis

| Project | Description | Stack |
|---|---|---|
| [socioeconomic-factors-analysis](https://github.com/DarkSwordman999/socioeconomic-factors-analysis) | Regional panel data, fixed effects, clustering and dashboard. In the [study](https://github.com/DarkSwordman999/socioeconomic-factors-analysis/blob/main/results/REPORT.md), a 1% increase in real income is associated with an estimated 1.18% decrease in poverty. | Python, pandas, statsmodels, scikit-learn, Streamlit, Docker |

### Language models

| Project | Description | Stack |
|---|---|---|
| [visual-prolog-llm](https://github.com/DarkSwordman999/visual-prolog-llm) | Fine-tuning a language model to generate Visual Prolog. Dataset from six sources, content-based language filtering, LoRA adapter for Qwen2.5-Coder-1.5B and numerical benchmark. Compiler-based evaluation is an ongoing research direction. | Python, PyTorch, Unsloth, LoRA / QLoRA, Google Colab |

</details>

<details>
<summary><strong>🏢 Enterprise ML and application architecture</strong></summary>

| Project | Description | Stack |
|---|---|---|
| [1c-enterprise-ml](https://github.com/DarkSwordman999/1c-enterprise-ml) | Customer churn prediction in 1C:Trade Management. Logistic regression implemented in BSL without an external ML service. On Online Retail II, selection of 10% of customers identified 634 churn cases versus 605 using recency ranking. [Load test](https://github.com/DarkSwordman999/1c-enterprise-ml/blob/main/docs/release-v1.1.md): 500,000 predictions in 186.65 seconds in a file-based database. | 1C:Enterprise 8.5, BSL, DCS, RLS, GitHub Actions |

</details>

<details>
<summary><strong>⚙️ Backend and databases</strong></summary>

### Yandex Practicum projects

| Project | Description | Stack |
|---|---|---|
| [kittygram-final-ad](https://github.com/DarkSwordman999/kittygram-final-ad) | Cat photo album with frontend and REST API | Django, React, Docker |
| [api-final-yatube-ad](https://github.com/DarkSwordman999/api-final-yatube-ad) | Social API: posts, comments, groups, subscriptions and JWT | Django REST Framework, SimpleJWT |
| [the_snake](https://github.com/DarkSwordman999/the_snake) | Snake game | Pygame, pytest |

### Database engineering

| Project | Description | Stack |
|---|---|---|
| [SALES](https://github.com/DarkSwordman999/SALES) | Retail sales and stock in PostgreSQL: 125,751 sale and return rows, 284,755 stock rows. End-to-end data import and report checks, competing sales of the last unit from two cash registers, recovery validation, SQL Server migration and index benchmarks on two million rows. | PostgreSQL, PL/pgSQL, T-SQL, C, C#, Python, PowerShell |
| [VUZ-db](https://github.com/DarkSwordman999/VUZ-db) | 32,593 enrollments and 10.7 million activity records from OULAD. The four-week cohort report took 5.43 seconds for direct computation and 0.099 ms after materialization. Transactional import, desktop reports and tested CSV export. | PostgreSQL, SQL, Python, Tkinter, GitHub Actions |
| [TAXI-db](https://github.com/DarkSwordman999/TAXI-db) | Chicago open-data API, analytical SQL reports, charts, interactive desktop application. [Date index benchmark](https://github.com/DarkSwordman999/TAXI-db/blob/main/docs/benchmark-date-index.md) on 730,000 rides: 168.570 ms to 0.956 ms median. | PostgreSQL, PL/pgSQL, Python, GitHub Actions |

### Python course taught by an industry practitioner

Instructor Alexey Tsymlov ([@Tsymlov](https://github.com/Tsymlov)), former leader in Sberbank's experimental ML systems department and commercial software engineer since 2006.

| Lab | Repository | Work |
|---|---|---|
| 6 | [lab6_Web](https://github.com/DarkSwordman999/lab6_Web) | Task API, Jinja2 pages, registration, login and signed tokens; 37 tests |
| 7 | [lab7_Databases](https://github.com/DarkSwordman999/lab7_Databases) | Student/course/grade database, JOIN reports, ORM and four migrations; 32 tests |
| 8 | [lab8_Ecosystem](https://github.com/DarkSwordman999/lab8_Ecosystem) | Booktracker with Open Library ISBN lookups, MVC, services and repository pattern; 44 tests |

Labs 1–5 were removed from the public list because of their limited practical value.

</details>

<details>
<summary><strong>💻 Native desktop software</strong></summary>

Both applications use **C++17 and Windows API (Win32)** directly.

| Project | Description | Stack |
|---|---|---|
| [Restaurant Order System](https://github.com/DarkSwordman999/restaurant-order-system) | Waiter and kitchen interface from table to service. PostgreSQL restores orders after restart, preserves original prices and records revenue once. Verified with two concurrent sessions. | Windows API, C++17, PostgreSQL, libpq |
| [DocStorage](https://github.com/DarkSwordman999/construction-doc-storage) | Native FHWA drawing catalog, SQLite and typo-tolerant trigram search. On a functional test collection of 10,000 synthetic cards, search took 51 ms and median edit save time decreased from 889 to 73 ms across seven runs. | Unicode Windows API, C++17, SQLite |

</details>
