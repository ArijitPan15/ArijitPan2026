-- Task: Find attempts with delays above two seconds
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[4],[8]]
-- Extended: [[2],[4],[8]]

SELECT id
FROM jobs
WHERE started - queued > 2;
