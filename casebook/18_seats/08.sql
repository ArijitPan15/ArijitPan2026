-- Task: Find adjacent free pairs by row and starting position
-- Columns: ["aisle","pos"]
-- Order: any
-- Sample: [["A",2],["B",1],["B",2]]
-- Extended: [["A",2],["B",1],["B",2]]

SELECT a.aisle, a.pos
FROM seats a
JOIN seats b ON a.aisle = b.aisle
  AND b.pos = a.pos + 1
WHERE a.customer IS NULL
  AND b.customer IS NULL;
