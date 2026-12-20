-- Task: Report rejected units by line accounting for reused unit numbers
-- Columns: ["line","rejected"]
-- Order: any
-- Sample: [["L1",2],["L2",2],["L3",3]]
-- Extended: [["L1",3],["L2",2],["L3",5]]

SELECT line, count(*) AS rejected
FROM batches
JOIN (
    SELECT DISTINCT batch, unit
    FROM faults
) ON batch = batches.id
GROUP BY line;
