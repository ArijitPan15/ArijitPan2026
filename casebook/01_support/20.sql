-- Task: Pair each arrival with the preceding arrival gap
-- Columns: ["id","gap"]
-- Order: any
-- Sample: [[1,null],[2,10],[3,2],[4,3],[5,5],[6,4],[7,4],[8,13]]
-- Extended: [[1,null],[2,10],[3,2],[4,3],[5,5],[6,4],[7,4],[8,13],[9,9],[10,6],[11,6]]

SELECT id, opened - lag(opened) OVER (ORDER BY opened) AS gap
FROM tickets;
