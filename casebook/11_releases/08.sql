-- Task: List successful test builds with no production attempts
-- Columns: ["service","version"]
-- Order: any
-- Sample: [["web","v4"]]
-- Extended: [["web","v4"]]

SELECT service, version
FROM deploys
WHERE env = 'test' AND outcome = 'ok'
EXCEPT
SELECT service, version
FROM deploys
WHERE env = 'prod';
