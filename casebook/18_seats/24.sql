-- Task: Return free positions common to rows A and B
-- Columns: ["pos"]
-- Order: any
-- Sample: [[2],[3]]
-- Extended: [[2],[3]]

SELECT pos
FROM seats
WHERE aisle = 'A'
  AND customer IS NULL
INTERSECT
SELECT pos
FROM seats
WHERE aisle = 'B' AND customer IS NULL;
