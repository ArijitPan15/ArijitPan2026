-- Task: List waiting jobs at second 28 including those that started later
-- Columns: ["id"]
-- Order: any
-- Sample: [[7],[8]]
-- Extended: [[7],[8]]

SELECT id
FROM jobs
WHERE queued <= 28 AND (started > 28 OR started IS NULL);
