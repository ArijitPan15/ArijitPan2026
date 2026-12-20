-- Task: List failed tasks with no successful retry
-- Columns: ["task"]
-- Order: any
-- Sample: [["sync"]]
-- Extended: [["sync"]]

SELECT task
FROM jobs
WHERE state = 'failed'
EXCEPT
SELECT task
FROM jobs
WHERE state = 'done';
