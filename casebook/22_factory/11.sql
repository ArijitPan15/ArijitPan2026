-- Task: Find the most frequent fault type per production line, retaining ties
-- Columns: ["line","code"]
-- Order: any
-- Sample: [["L1","dent"],["L2","scratch"],["L3","stain"]]
-- Extended: [["L1","dent"],["L2","scratch"],["L3","stain"]]

WITH r AS (
    SELECT line, code, rank() OVER (PARTITION BY line ORDER BY count(*) DESC) AS rn
    FROM batches
    JOIN faults ON batch = batches.id
    GROUP BY line, code
)
SELECT line, code
FROM r
WHERE rn = 1;
