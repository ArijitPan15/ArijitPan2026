-- Task: Count rides by boarding hour
-- Columns: ["hour","rides"]
-- Order: any
-- Sample: [[7,4],[8,1],[9,1],[10,1],[11,1]]
-- Extended: [[7,4],[8,1],[9,1],[10,1],[11,1],[12,3]]

SELECT start / 60 AS hour, count(*) AS rides
FROM trips
GROUP BY hour;
