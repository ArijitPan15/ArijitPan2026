-- Task: Calculate the revenue still available in free seats per row
-- Columns: ["aisle","potential"]
-- Order: any
-- Sample: [["A",450],["B",1000]]
-- Extended: [["A",450],["B",1000],["C",200]]

SELECT aisle, sum(price) AS potential
FROM seats
WHERE customer IS NULL
GROUP BY aisle;
