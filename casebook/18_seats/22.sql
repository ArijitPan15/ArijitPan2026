-- Task: Find buyers whose seats are all in a single contiguous block
-- Columns: ["customer"]
-- Order: any
-- Sample: [["Jon"],["Max"]]
-- Extended: [["Ivy"],["Jon"],["Kai"],["Max"],["Rio"]]

SELECT customer
FROM seats
WHERE customer IS NOT NULL
GROUP BY customer
HAVING count(DISTINCT aisle) = 1 AND max(pos)-min(pos) + 1 = count(*);
