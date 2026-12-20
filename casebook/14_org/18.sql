-- Task: Show employee depth starting with zero at the root
-- Columns: ["id","depth"]
-- Order: any
-- Sample: [[1,0],[2,1],[3,1],[4,2],[5,2],[6,2],[8,2],[7,3]]
-- Extended: [[1,0],[2,1],[3,1],[4,2],[5,2],[6,2],[8,2],[7,3],[11,3],[9,3],[10,3]]

WITH RECURSIVE tree(id, depth) AS (
    SELECT id, 0
    FROM staff
    WHERE boss IS NULL
    UNION ALL SELECT s.id, t.depth + 1
    FROM staff s
    JOIN tree t ON s.boss = t.id
)
SELECT id, depth
FROM tree;
