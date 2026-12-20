-- Task: Calculate the clean batch rate as a percentage to one decimal
-- Columns: ["clean_pct"]
-- Order: any
-- Sample: [[20.0]]
-- Extended: [[14.3]]

SELECT round(100.0 * avg(id NOT IN (
    SELECT batch
    FROM faults
)), 1) AS clean_pct
FROM batches;
