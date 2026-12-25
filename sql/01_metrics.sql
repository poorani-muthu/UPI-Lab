-- Input volumes in millions. Rates are fractions. All derived counts are estimates.
CREATE TABLE metrics AS
WITH estimates AS (
 SELECT *, Volume*Approved AS PassM, Volume*BD AS BusinessM, Volume*TD AS TechM,
        Reversals*(1-Success) AS UnconfirmedM,
        CASE WHEN Volume>=500 THEN '500m+' WHEN Volume>=100 THEN '100–499m' ELSE 'Below 100m' END AS Tier
 FROM raw
), history AS (
 SELECT *, lag(TD) OVER w AS PrevTD, lag(Period) OVER w AS Prior,
        rank() OVER (PARTITION BY Period ORDER BY TechM DESC) AS ImpactRank,
        rank() OVER (PARTITION BY Period ORDER BY UnconfirmedM DESC) AS RevRank
 FROM estimates WINDOW w AS (PARTITION BY Member ORDER BY Period)
)
SELECT *, round(100*(TD-PrevTD),4) AS ChangePP,
 CASE WHEN PrevTD IS NULL THEN 'No baseline' WHEN round(100*(TD-PrevTD),4)>=0.50 THEN 'Up 0.50 pp+'
 WHEN round(100*(TD-PrevTD),4)<=-0.50 THEN 'Down 0.50 pp+' ELSE 'Within band' END AS Signal,
 CASE WHEN ImpactRank<=5 AND RevRank<=5 THEN 'Joint review'
 WHEN ImpactRank<=5 THEN 'Engineering' WHEN RevRank<=5 THEN 'Reversal ops' ELSE 'Monitor' END AS Owner
FROM history;
CREATE TABLE national AS
WITH d AS (SELECT *, Volume/cast(strftime('%d',date(Period||'-01','+1 month','-1 day')) AS INT) AS Daily,
 Crore*10.0/Volume AS Ticket FROM network)
SELECT *, Daily/LAG(Daily) OVER (ORDER BY Period)-1 AS Growth FROM d;
