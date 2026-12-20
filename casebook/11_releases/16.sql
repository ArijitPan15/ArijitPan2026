-- Task: List service versions attempted more than once in production excluding rollbacks
-- Columns: ["service","version"]
-- Order: any
-- Sample: [["api","v2"],["web","v3"]]
-- Extended: [["api","v2"],["web","v3"]]

SELECT service, version
FROM deploys
WHERE env = 'prod' AND outcome <> 'rollback'
GROUP BY service, version
HAVING count(*) > 1;
