-- Task: Count deployment events in each occupied six hour interval
-- Columns: ["bucket","events"]
-- Order: any
-- Sample: [[0,3],[6,4],[12,3]]
-- Extended: [[0,3],[6,4],[12,3],[18,3]]

SELECT hour / 6 * 6 AS bucket, count(*) AS events
FROM deploys
GROUP BY bucket;
