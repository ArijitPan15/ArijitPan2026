-- Task: Calculate average total goals per fixture to two decimals
-- Columns: ["mean_goals"]
-- Order: any
-- Sample: [[2.75]]
-- Extended: [[2.73]]

SELECT round(avg(hg + ag), 2) AS mean_goals
FROM games;
