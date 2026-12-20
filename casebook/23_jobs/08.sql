-- Task: Count attempts per task with retries
-- Columns: ["task","attempts"]
-- Order: any
-- Sample: [["mail",2],["sync",2]]
-- Extended: [["bill",2],["mail",2],["sync",2]]

SELECT task, count(*) AS attempts
FROM jobs
GROUP BY task
HAVING count(*) > 1;
