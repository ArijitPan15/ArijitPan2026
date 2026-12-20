-- Task: Calculate each line's yield percentage to two decimals after deduplicating rejected units
-- Columns: ["line","yield_pct"]
-- Order: any
-- Sample: [["L1",98.4],["L2",98.95],["L3",92.5]]
-- Extended: [["L1",98.54],["L2",98.95],["L3",93.75]]

WITH rejects AS (
    SELECT batch, count(DISTINCT unit) AS n
    FROM faults
    GROUP BY batch
)
SELECT line, round(100.0 * sum(units - coalesce(n, 0)) / sum(units), 2) AS yield_pct
FROM batches
LEFT JOIN rejects ON batch = batches.id
GROUP BY line;
