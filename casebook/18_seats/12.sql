-- Task: Calculate occupancy percentage per row to one decimal
-- Columns: ["aisle","pct"]
-- Order: any
-- Sample: [["A",50.0],["B",33.3]]
-- Extended: [["A",50.0],["B",33.3],["C",83.3]]

SELECT aisle, round(100.0 * count(customer) / count(*), 1) AS pct
FROM seats
GROUP BY aisle;
