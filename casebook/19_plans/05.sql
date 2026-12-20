-- Task: Count subscription starts by month
-- Columns: ["start","signups"]
-- Order: any
-- Sample: [[1,2],[2,1],[4,1],[5,1],[6,2]]
-- Extended: [[1,2],[2,1],[3,1],[4,1],[5,1],[6,2],[8,2]]

SELECT start, count(*) AS signups
FROM subs
GROUP BY start;
