-- Task: Find customers with seats in multiple rows
-- Columns: ["customer"]
-- Order: any
-- Sample: [["Uma"]]
-- Extended: [["Uma"]]

SELECT customer
FROM seats
WHERE customer IS NOT NULL
GROUP BY customer
HAVING count(DISTINCT aisle) > 1;
