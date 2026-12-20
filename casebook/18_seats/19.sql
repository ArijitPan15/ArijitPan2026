-- Task: Number the free seats in each row from left to right
-- Columns: ["id","free_number"]
-- Order: any
-- Sample: [[2,1],[3,2],[6,3],[7,1],[8,2],[9,3],[11,4]]
-- Extended: [[2,1],[3,2],[6,3],[7,1],[8,2],[9,3],[11,4],[18,1]]

SELECT id, row_number() OVER (PARTITION BY aisle ORDER BY pos) AS free_number
FROM seats
WHERE customer IS NULL;
