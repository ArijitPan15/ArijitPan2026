-- Task: Find owners with multiple unresolved tickets
-- Columns: ["owner","backlog"]
-- Order: any
-- Sample: [[1,2]]
-- Extended: [[1,2]]

SELECT owner, count(*) AS backlog
FROM tickets
WHERE finish IS NULL
  AND owner IS NOT NULL
GROUP BY owner
HAVING count(*) > 1;
