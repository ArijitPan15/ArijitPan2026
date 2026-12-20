-- Task: Calculate the first hour when at least two deliveries were complete
-- Columns: ["hour"]
-- Order: required
-- Sample: [[30]]
-- Extended: [[30]]

SELECT hour
FROM scans
WHERE event = 'delivered'
ORDER BY hour
LIMIT 1 OFFSET 1;
