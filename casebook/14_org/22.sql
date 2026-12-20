-- Task: Compute the size of each employee's subtree including themselves
-- Columns: ["root","size"]
-- Order: any
-- Sample: [[1,8],[2,4],[3,3],[4,2],[5,1],[6,1],[7,1],[8,1]]
-- Extended: [[1,11],[2,5],[3,5],[4,3],[5,1],[6,1],[7,1],[8,3],[9,1],[10,1],[11,1]]

WITH RECURSIVE sub(root, id) AS (
    SELECT id, id
    FROM staff
    UNION ALL SELECT t.root, s.id
    FROM sub t
    JOIN staff s ON s.boss = t.id
)
SELECT root, count(*) AS size
FROM sub
GROUP BY root;
