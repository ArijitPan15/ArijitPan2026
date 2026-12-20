-- Task: List free seats with an occupied neighbor to the left
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[6],[11]]
-- Extended: [[2],[6],[11],[18]]

SELECT a.id
FROM seats a
JOIN seats b ON a.aisle = b.aisle
  AND a.pos = b.pos + 1
WHERE a.customer IS NULL
  AND b.customer IS NOT NULL;
