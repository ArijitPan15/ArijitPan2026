-- Task: Find batches with zero faults
-- Columns: ["id"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3]]

SELECT id
FROM batches
WHERE id NOT IN (
    SELECT batch
    FROM faults
);
