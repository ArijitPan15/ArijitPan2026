-- Task: Find production versions that succeeded after a failure of the same release
-- Columns: ["service","version"]
-- Order: any
-- Sample: [["api","v2"],["web","v3"]]
-- Extended: [["api","v2"],["web","v3"]]

SELECT DISTINCT a.service, a.version
FROM deploys a
JOIN deploys b ON a.service = b.service
  AND a.version = b.version
  AND a.hour < b.hour
WHERE a.env = 'prod' AND b.env = 'prod' AND a.outcome = 'fail' AND b.outcome = 'ok';
