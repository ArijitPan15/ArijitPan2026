-- Task: Measure elapsed time since the previous stage per event, null if first
-- Columns: ["id","delay"]
-- Order: any
-- Sample: [[1,null],[3,2],[6,3],[10,3],[2,null],[4,1],[5,null],[8,2],[7,null],[9,2]]
-- Extended: [[1,null],[3,2],[6,3],[10,3],[2,null],[4,1],[5,null],[8,2],[7,null],[9,2],[12,3],[11,null],[13,3],[14,2],[15,2],[16,null]]

SELECT id, day - lag(day) OVER (PARTITION BY app ORDER BY id) AS delay
FROM events;
