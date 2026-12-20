-- Task: Compute delay from first successful test to first later production success per promoted build
-- Columns: ["service","version","hours"]
-- Order: any
-- Sample: [["api","v1",2],["api","v2",6]]
-- Extended: [["api","v1",2],["api","v2",6]]

SELECT t.service, t.version, min(p.hour)-min(t.hour) AS hours
FROM deploys t
JOIN deploys p ON t.service = p.service
  AND t.version = p.version
  AND p.hour > t.hour
WHERE t.env = 'test' AND p.env = 'prod' AND t.outcome = 'ok' AND p.outcome = 'ok'
GROUP BY t.service, t.version;
