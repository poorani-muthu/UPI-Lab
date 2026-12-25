-- Only one reporting population per period. Never add beneficiary and remitter volumes.
CREATE VIEW totals AS
SELECT Period,COUNT(*) AS Members,SUM(Volume) AS AttemptsM,SUM(PassM)/SUM(Volume) AS Approval,
 SUM(BusinessM) AS BDM,SUM(TechM) AS TDM,SUM(TechM)/SUM(Volume) AS TDRate,
 SUM(Reversals) AS ReversalM,1-SUM(UnconfirmedM)/SUM(Reversals) AS SuccessRate,
 SUM(UnconfirmedM) AS UnconfirmedM,SUM(Signal='Up 0.50 pp+') AS Flags,
 SUM(Owner!='Monitor') AS Reviews FROM metrics GROUP BY Period;
CREATE VIEW scenarios AS
SELECT Period,Member,Tier,TechM,Scenario,Share,TechM*Share AS ExtraM
FROM metrics CROSS JOIN (SELECT 'Low 05%' Scenario,0.05 Share UNION ALL SELECT 'Base 10%',0.10 UNION ALL SELECT 'High 20%',0.20);
CREATE VIEW shortlist AS SELECT Period,Member,Owner,ImpactRank,RevRank,TechM,UnconfirmedM,Signal
FROM metrics WHERE Owner!='Monitor' ORDER BY Period DESC,ImpactRank;
