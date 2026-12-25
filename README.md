## Explore the project

[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-View_Interactive_Report-00796B)](https://poorani-muthu.github.io/UPI-Lab/)

[Download Power BI Report](./UPI-Payment-Reliability.pbix) | [View SQL Analysis](./sql/) | [Python Pipeline](./run.py)

**Tools:** Python | SQL | SQLite | Power BI | DAX | Power Query

---

# UPI Lab | Which remitter members should operations review first?

Historical UPI reliability case study by Poorani Muthu. I used Python, SQLite, Power Query and DAX to separate remitter volume, technical decline rates and debit reversal performance.

**August 2025 decision** — Start with Bank Of India. Its published technical decline rate rose from 0.99% in May to 4.32% in August. Multiplying its August volume of 605.10 million by 4.32% gives about 26.14 million technical declines. Ask for incident logs and reversal posting records. The public data cannot establish fault or final customer outcomes.

| August finding | Operational use |
|---|---|
| 112.82m estimated technical declines across the top 50 | Size the engineering review |
| 20 of 49 comparable members up at least 0.50 percentage points | Review changes at member level |
| 7 members in the union of two top-five lists | Coordinate engineering and reversal operations |
| 11.28m incremental approvals under a 10% conversion assumption | Test a hypothesis in a pilot |

## Reproduce

Download and extract the project. Run `python run.py` with Python 3.11+ or double-click START_WINDOWS.cmd. No additional packages needed. Open [the browser dashboard](docs/index.html) locally. Open [UPILab.pbip](powerbi/UPILab.pbip) with its sibling directories intact, then Refresh. See [the guide](UPI-Guide.pdf) for checks and publication steps.

- [Inputs and source notes](SOURCES.md) cover 150 member snapshots and eight national months.
- [SQL](sql/) builds member history, weighted rates, scenarios and review lists. [Python](run.py) validates extracts, exports CSVs, writes SQLite and refreshes the embedded report data.
- [Measures](powerbi/measures.dax) document the calculations already in the report. The two tables are intentionally independent.
- [Outputs](outputs/) include a proposed shortlist. Ranks use the full monthly cohort and remain fixed under filtering.

**Limitations** — Handled as a frozen historical extract. Member snapshots skip months and the top 50 can change. Calculated counts inherit published rounding. National totals use a separate series. Escalation rules and scenarios are analytical choices. No individual transactions, personal data or verified financial losses are represented.

