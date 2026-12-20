-- Task: Find lines producing batches of 75 or more units without any defects
-- Columns: ["line"]
-- Order: any
-- Sample: [["L1"]]
-- Extended: [["L1"]]

SELECT DISTINCT line
FROM batches
WHERE units >= 75
  AND id NOT IN (
    SELECT batch
    FROM faults
);
