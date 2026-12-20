-- Task: Return pending tasks in FIFO order using job ID to break ties
-- Columns: ["task"]
-- Order: required
-- Sample: [["export"],["index"]]
-- Extended: [["export"],["index"],["digest"]]

SELECT task
FROM jobs
WHERE state = 'queued'
ORDER BY queued, id;
