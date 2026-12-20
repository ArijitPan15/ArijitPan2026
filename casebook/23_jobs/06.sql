-- Task: Show execution time for each completed or failed attempt
-- Columns: ["id","runtime"]
-- Order: any
-- Sample: [[1,4],[2,12],[3,2],[4,11],[5,5]]
-- Extended: [[1,4],[2,12],[3,2],[4,11],[5,5],[10,5],[11,2]]

SELECT id, ended - started AS runtime
FROM jobs
WHERE ended IS NOT NULL;
