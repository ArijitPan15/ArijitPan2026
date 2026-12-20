-- Task: Show the change from the previous valid temperature at each valid observation
-- Columns: ["id","change"]
-- Order: any
-- Sample: [[2,null],[6,10],[8,1],[10,-5],[1,null],[3,2],[5,1],[7,-7]]
-- Extended: [[2,null],[6,10],[8,1],[10,-5],[12,0],[1,null],[3,2],[5,1],[7,-7],[11,-10],[13,null],[14,1]]

SELECT id, temp - lag(temp) OVER (PARTITION BY site ORDER BY hour) AS change
FROM readings
WHERE temp IS NOT NULL;
