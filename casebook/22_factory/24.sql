-- Task: Find the batch with the most accepted units, lowest ID breaking ties
-- Columns: ["id","good"]
-- Order: required
-- Sample: [[2,99]]
-- Extended: [[2,99]]

SELECT b.id, units - count(DISTINCT unit) AS good
FROM batches b
LEFT JOIN faults ON b.id = batch
GROUP BY b.id, units
ORDER BY good DESC, b.id
LIMIT 1;
