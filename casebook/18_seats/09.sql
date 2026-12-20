-- Task: List triples of adjacent free seats by row and starting position
-- Columns: ["aisle","pos"]
-- Order: any
-- Sample: [["B",1]]
-- Extended: [["B",1]]

SELECT a.aisle, a.pos
FROM seats a
JOIN seats b ON a.aisle = b.aisle
  AND b.pos BETWEEN a.pos
  AND a.pos + 2
WHERE b.customer IS NULL
GROUP BY a.aisle, a.pos
HAVING count(*) = 3;
