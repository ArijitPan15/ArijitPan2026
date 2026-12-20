-- Task: Find dispatched quantities as positive values
-- Columns: ["id","dispatched"]
-- Order: any
-- Sample: [[4,20],[5,4],[6,25],[8,1]]
-- Extended: [[4,20],[5,4],[6,25],[8,1],[11,11],[12,14]]

SELECT id, -units AS dispatched
FROM moves
WHERE units < 0;
