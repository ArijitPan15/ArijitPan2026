-- Task: Return the cheapest available seat with lowest ID breaking ties
-- Columns: ["id"]
-- Order: required
-- Sample: [[2]]
-- Extended: [[2]]

SELECT id
FROM seats
WHERE customer IS NULL
ORDER BY price, id
LIMIT 1;
