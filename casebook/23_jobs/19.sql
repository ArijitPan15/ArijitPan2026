-- Task: Identify jobs still running for more than 15 seconds at second 45
-- Columns: ["id"]
-- Order: any
-- Sample: [[6]]
-- Extended: [[6]]

SELECT id
FROM jobs
WHERE state = 'running' AND 45 - started > 15;
