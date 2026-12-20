-- Task: List line names where every batch has at least one fault
-- Columns: ["line"]
-- Order: any
-- Sample: [["L2"],["L3"]]
-- Extended: [["L2"],["L3"]]

SELECT line
FROM batches
GROUP BY line
HAVING min(id IN (
    SELECT batch
    FROM faults
)) = 1;
