-- Task: Identify consecutive production attempts by a different operator on the same service
-- Columns: ["id"]
-- Order: any
-- Sample: [[5],[6],[8]]
-- Extended: [[5],[6],[8]]

WITH seq AS (
    SELECT id, operator, lag(operator) OVER (PARTITION BY service ORDER BY id) AS prior
    FROM deploys
    WHERE env = 'prod'
)
SELECT id
FROM seq
WHERE operator <> prior;
