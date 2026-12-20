-- Task: List loans returned exactly on their due day
-- Columns: ["id"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3]]

SELECT id
FROM loans
WHERE returned = due;
