-- Task: Find months with at least two subscription endings
-- Columns: ["finish"]
-- Order: any
-- Sample: [[7]]
-- Extended: [[7]]

SELECT finish
FROM subs
WHERE finish IS NOT NULL
GROUP BY finish
HAVING count(*) >= 2;
