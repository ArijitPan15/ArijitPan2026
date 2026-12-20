-- Task: Return batches whose rejected percentage exceeds 3 percent
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[4]]
-- Extended: [[1],[4],[6]]

SELECT b.id
FROM batches b
JOIN faults ON batch = b.id
GROUP BY b.id, units
HAVING count(DISTINCT unit)*100 > units * 3;
