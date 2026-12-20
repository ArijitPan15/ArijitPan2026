-- Task: Count unique rejected units per batch including clean batches
-- Columns: ["id","rejected"]
-- Order: any
-- Sample: [[1,2],[2,1],[3,0],[4,3],[5,1]]
-- Extended: [[1,2],[2,1],[3,0],[4,3],[5,1],[6,2],[7,1]]

SELECT b.id, count(DISTINCT f.unit) AS rejected
FROM batches b
LEFT JOIN faults f ON batch = b.id
GROUP BY b.id;
