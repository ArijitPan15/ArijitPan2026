-- Task: Find the oldest unstarted job's waiting time at second 45
-- Columns: ["age"]
-- Order: any
-- Sample: [[18]]
-- Extended: [[18]]

SELECT 45 - min(queued) AS age
FROM jobs
WHERE started IS NULL;
