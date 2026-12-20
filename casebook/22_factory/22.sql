-- Task: Find batches that were faster per unit than the previous batch on that line
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[5]]
-- Extended: [[3],[7],[5],[6]]

WITH r AS (
    SELECT id, 1.0 * minutes / units AS rate, lag(1.0 * minutes / units) OVER (PARTITION BY line ORDER BY id) AS prior
    FROM batches
)
SELECT id
FROM r
WHERE rate < prior;
