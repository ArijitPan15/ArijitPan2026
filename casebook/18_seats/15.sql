-- Task: Find rows where at least half the seats are free
-- Columns: ["aisle"]
-- Order: any
-- Sample: [["A"],["B"]]
-- Extended: [["A"],["B"]]

SELECT aisle
FROM seats
GROUP BY aisle
HAVING 2 * count(customer) <= count(*);
