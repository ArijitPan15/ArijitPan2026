-- Task: Report each rollback and the prior production version attempted on that service
-- Columns: ["id","prior"]
-- Order: any
-- Sample: [[6,"v2"]]
-- Extended: [[6,"v2"]]

WITH attempts AS (
    SELECT id, outcome, lag(version) OVER (PARTITION BY service ORDER BY hour) AS prior
    FROM deploys
    WHERE env = 'prod'
)
SELECT id, prior
FROM attempts
WHERE outcome = 'rollback';
