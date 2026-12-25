# Source register

The bundled CSVs contain factual numeric extracts and member names. No synthetic observations, interpolated months or customer-level records were added. Links can change or display newer dates. Reproduction runs offline from the supplied extracts.

| File and period | Table and provenance |
|---|---|
| members.csv 2025-08 | [NPCI UPI ecosystem statistics](https://www.npci.org.in/what-we-do/upi/upi-ecosystem-statistics), indexed August 2025 edition, Top 50 Member Remitter Performance, positions 1–50 |
| members.csv 2025-05 | [HelloBanker, June 19 2025](https://hellobanker.in/top-banks-in-upi-payments-for-may-2025-check-sbi-pnb-bob-hdfc-icici-rank/), republished remitter table, positions 1–50 |
| members.csv 2025-03 | [HelloBanker, April 2025](https://hellobanker.in/upi-top-bank-in-march-2025-sbi-or-hdfc-or-bob-which-is-the-top-upi-bank-check-here/), republished remitter table, positions 1–50 |
| network.csv Jan–Aug 2025 | [HelloBanker national statistics table](https://hellobanker.in/will-upi-be-free-or-paid-will-you-have-to-pay-charges/), monthly volume in millions and value in INR crore. August volume and value also match NPCI's P2P and P2M total row. |

Member data are historical published summaries. The source dashes for Tri O Tech Solutions Private Limited mean missing reversal volume. A reported 0% success on that row has no weight. Percentages are stored as fractions in SQLite. Exact label matching preserves separate products. The August top 50 sum to 20,779.42m compared with national product volume of 20,008.31m. The tables measure different scopes. No adjustment or cross-table market share is inferred.

BD means business decline. TD means technical decline. Gap m estimates the complement of published reversal success, with no promised timeline or final status inferred. Owner, tier, signal, rank and conversion scenarios are derived here. Verify source terms before redistributing data commercially.
