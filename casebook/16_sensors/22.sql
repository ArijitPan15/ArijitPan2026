-- Task: Report valid reading percentage per site to two decimals
-- Columns: ["site","pct"]
-- Order: any
-- Sample: [["Bay",80.0],["Hill",80.0]]
-- Extended: [["Bay",83.33],["Hill",83.33],["Lake",100.0]]

SELECT site, round(100.0 * count(temp) / count(*), 2) AS pct
FROM readings
GROUP BY site;
