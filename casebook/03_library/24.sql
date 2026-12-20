-- Task: Count new loans in each occupied seven-day week starting on day 1
-- Columns: ["week","checkouts"]
-- Order: any
-- Sample: [[1,2],[3,2],[5,2],[6,1]]
-- Extended: [[1,2],[2,1],[3,3],[5,2],[6,2],[7,1]]

SELECT (start - 1) / 7 + 1 AS week, count(*) AS checkouts
FROM loans
GROUP BY week;
