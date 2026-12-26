# UPI Lab | Which payment partners should operations review first?
[![View Dashboard](https://img.shields.io/badge/View_Dashboard-00796B?style=for-the-badge&logo=github&logoColor=white)](https://poorani-muthu.github.io/UPI-Lab/)

[Download the Power BI report](https://raw.githubusercontent.com/poorani-muthu/UPI-Lab/main/UPI-Payment-Reliability.pbix) · [Review the SQL](sql/) · [See the data sources](SOURCES.md)

Poorani Muthu · Payments analytics · Python, SQLite, Power BI, Power Query and DAX

**Seven of the 50 remitter members accounted for 63.2% of estimated technical declines in August 2025.** I built a review queue that gives engineering and reversal operations a shared starting point. The seven members accounted for 71.34 million of the estimated 112.82 million technical declines in the published top 50.

## A one-minute walkthrough

1. Open **Benchmark** and search for `Bank Of India`. Find the exact row because the search also matches longer names. Its technical decline rate rose from 0.99% in May to 4.32% in August, a 3.33 percentage point increase.
2. Click **Reset** and open **Declines**. Bank of India and State Bank of India together accounted for about 43% of estimated technical declines. Compare their rates alongside their transaction volumes.
3. Open **Action plan**. Three members qualify for both reviews. Start with Bank of India and request incident logs, response codes and final reversal postings before assigning a cause.

## How I prioritised the work

I ranked members separately by estimated technical declines and by the estimated gap in successful debit reversals. The five largest on each list yielded [seven distinct members](outputs/shortlist.csv) after accounting for three overlaps.

| Proposed owner | August 2025 members | Evidence to request |
|---|---|---|
| Joint review | Bank of India, Union Bank of India, India Post Payments Bank | Incident windows and final posting status |
| Engineering | State Bank of India, Baroda U.P. Bank | Timeout, response code and retry logs |
| Reversal operations | Indian Bank, Indian Overseas Bank | Reversal ageing and posting records |

## What the seven pages show

| Page | Finding or decision |
|---|---|
| Overview | Volume-weighted approval was 92.49% across the August top 50. |
| Benchmark | 20 of 49 members with a prior match saw technical decline rates rise by at least 0.50 percentage points. |
| Declines | Separating business declines (6.97%) from technical declines (0.54%) helps route investigations. |
| Reversals | 49 of 50 members reported a reversal count. Weighted success was 81.91% across 67.20 million reported reversals. |
| Trends | National daily volume grew 2.78% from July to August, reaching 645.43 million transactions per day. |
| Opportunity | If 10% of technical declines converted to approvals, the model estimates 11.28 million additional approvals. This is a scenario, not a measured gain. |
| Action plan | Seven proposed reviews cover 63.2% of estimated technical declines in the cohort. |

## Method and limits

- **Coverage.** The [150 remitter records](data/members.csv) cover March, May and August 2025. August comes from NPCI's published table and the earlier snapshots come from HelloBanker's reproductions. The [national series](data/network.csv) covers January through August. National product totals and top-50 remitter volumes have different scopes and are analysed separately.
- **Calculations.** I multiplied reported volume by the published technical decline rate to estimate counts. For the reversal gap, I multiplied reported reversals by one minus the success rate. A missing reversal count stays blank. Published rounding affects both estimates.
- **Interpretation.** The watchlist compares the previous available observation for the same member name. Its threshold and the top-five rule are analytical choices. Aggregate data cannot establish fault, final customer losses or the effect of a proposed intervention.

## Reproduce the analysis

The browser dashboard works without a sign-in. To rebuild locally, download and extract the repository, then run the following from its root with Python 3.11 or later. Close Power BI first.

```powershell
python run.py
```

On Windows, you can also double-click `START_WINDOWS.cmd`. The [pipeline](run.py) runs 12 checks, writes the [CSV outputs](outputs/) and local SQLite database, regenerates the HTML dashboard and updates the embedded Power Query tables in the project.

Open [UPILab.pbip](powerbi/UPILab.pbip) with both sibling folders intact and select **Refresh**. The downloadable PBIX is a separate saved snapshot. See the [26 DAX measures](powerbi/measures.dax), [SQL calculations](sql/01_metrics.sql), [decision rules](sql/02_decisions.sql) and [setup guide](UPI-Guide.pdf).
