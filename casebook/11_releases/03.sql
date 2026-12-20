-- Task: List distinct production service and version pairs
-- Columns: ["service","version"]
-- Order: any
-- Sample: [["api","v1"],["web","v2"],["api","v2"],["web","v3"]]
-- Extended: [["api","v1"],["web","v2"],["api","v2"],["web","v3"],["jobs","v1"],["api","v3"]]

SELECT DISTINCT service, version
FROM deploys
WHERE env = 'prod';
