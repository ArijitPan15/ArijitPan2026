-- Task: List each row's first free seat position
-- Columns: ["aisle","first_free"]
-- Order: any
-- Sample: [["A",2],["B",1]]
-- Extended: [["A",2],["B",1],["C",6]]

SELECT aisle, min(pos) AS first_free
FROM seats
WHERE customer IS NULL
GROUP BY aisle;
