-- Task: Return all batches with both stains and dents
-- Columns: ["batch"]
-- Order: any
-- Sample: [[1],[4]]
-- Extended: [[1],[4]]

SELECT batch
FROM faults
WHERE code IN ('stain', 'dent')
GROUP BY batch
HAVING count(DISTINCT code) = 2;
