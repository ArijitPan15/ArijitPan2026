-- Task: Compute unsold capacity per row
-- Columns: ["aisle","free"]
-- Order: any
-- Sample: [["A",3],["B",4]]
-- Extended: [["A",3],["B",4],["C",1]]

SELECT aisle, count(*)-count(customer) AS free
FROM seats
GROUP BY aisle;
