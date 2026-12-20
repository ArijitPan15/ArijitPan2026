-- Task: Find the first defective unit number in each affected batch
-- Columns: ["batch","first_reject"]
-- Order: any
-- Sample: [[1,3],[2,50],[4,1],[5,42]]
-- Extended: [[1,3],[2,50],[4,1],[5,42],[6,22],[7,18]]

SELECT batch, min(unit) AS first_reject
FROM faults
GROUP BY batch;
