-- Task: Find each successful task's elapsed time from its very first enqueue to completion
-- Columns: ["task","elapsed"]
-- Order: any
-- Sample: [["clean",6],["mail",10],["report",15]]
-- Extended: [["bill",11],["clean",6],["mail",10],["report",15]]

SELECT task, max(CASE WHEN state = 'done' THEN ended END)-min(queued) AS elapsed
FROM jobs
GROUP BY task
HAVING sum(state = 'done') > 0;
