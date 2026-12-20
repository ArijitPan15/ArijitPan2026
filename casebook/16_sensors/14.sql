-- Task: Compute cumulative rain per site at each reading
-- Columns: ["id","rain_to_date"]
-- Order: any
-- Sample: [[2,1],[4,4],[6,4],[8,4],[10,6],[1,0],[3,2],[5,6],[7,6],[9,7]]
-- Extended: [[2,1],[4,4],[6,4],[8,4],[10,6],[12,10],[1,0],[3,2],[5,6],[7,6],[9,7],[11,7],[13,0],[14,2]]

SELECT id, sum(rain) OVER (PARTITION BY site ORDER BY hour) AS rain_to_date
FROM readings;
