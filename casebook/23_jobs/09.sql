-- Task: Return tasks that succeeded after failing
-- Columns: ["task"]
-- Order: any
-- Sample: [["mail"]]
-- Extended: [["bill"],["mail"]]

SELECT task
FROM jobs
GROUP BY task
HAVING min(CASE WHEN state = 'failed' THEN id END) < max(CASE WHEN state = 'done' THEN id END);
