-- Task: Count arrivals by occupied 15 minute bucket start
-- Columns: ["start_min","arrivals"]
-- Order: any
-- Sample: [[0,3],[15,4],[30,1]]
-- Extended: [[0,3],[15,4],[30,1],[45,2],[60,1]]

SELECT opened / 15 * 15 AS start_min, count(*) AS arrivals
FROM tickets
GROUP BY start_min;
