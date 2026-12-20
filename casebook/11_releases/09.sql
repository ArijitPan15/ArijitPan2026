-- Task: Identify successful production deployments without a prior successful test of that build
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[9]]
-- Extended: [[3],[9],[11]]

SELECT id
FROM deploys p
WHERE env = 'prod' AND outcome = 'ok' AND NOT EXISTS (
    SELECT 1
    FROM deploys t
    WHERE t.service = p.service AND t.version = p.version AND t.env = 'test' AND t.outcome = 'ok' AND t.hour < p.hour
);
