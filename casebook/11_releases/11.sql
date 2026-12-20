-- Task: Find the latest successful or restored version in production per service
-- Columns: ["service","version"]
-- Order: any
-- Sample: [["api","v2"],["web","v3"]]
-- Extended: [["api","v2"],["web","v3"],["jobs","v1"]]

SELECT service, version
FROM deploys
WHERE id IN (
    SELECT max(id)
    FROM deploys
    WHERE env = 'prod' AND outcome IN ('ok', 'rollback')
    GROUP BY service
);
