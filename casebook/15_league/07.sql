-- Task: Compute home goals as a percentage of all goals to two decimals
-- Columns: ["pct"]
-- Order: any
-- Sample: [[59.09]]
-- Extended: [[60.0]]

SELECT round(100.0 * sum(hg) / sum(hg + ag), 2) AS pct
FROM games;
