-- Task: Report the task-level completion percentage to two decimals
-- Columns: ["pct"]
-- Order: any
-- Sample: [[42.86]]
-- Extended: [[44.44]]

SELECT round(100.0 * count(DISTINCT CASE WHEN state = 'done' THEN task END) / count(DISTINCT task), 2) AS pct
FROM jobs;
