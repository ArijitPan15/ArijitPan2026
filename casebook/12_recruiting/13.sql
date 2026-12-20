-- Task: Find days with at least two events
-- Columns: ["day","activity"]
-- Order: any
-- Sample: [[4,2],[7,2]]
-- Extended: [[4,2],[7,2]]

SELECT day, count(*) AS activity
FROM events
GROUP BY day
HAVING count(*) >= 2;
