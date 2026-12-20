-- Task: Measure queue delay for all started attempts
-- Columns: ["id","delay"]
-- Order: any
-- Sample: [[1,1],[2,3],[3,2],[4,3],[5,1],[6,2],[8,4]]
-- Extended: [[1,1],[2,3],[3,2],[4,3],[5,1],[6,2],[8,4],[10,2],[11,1]]

SELECT id, started - queued AS delay
FROM jobs
WHERE started IS NOT NULL;
