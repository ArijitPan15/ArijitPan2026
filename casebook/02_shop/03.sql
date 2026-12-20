-- Task: Show total units in each nonempty basket
-- Columns: ["basket","units"]
-- Order: any
-- Sample: [[1,3],[2,1],[3,3],[4,1],[5,4]]
-- Extended: [[1,3],[2,1],[3,3],[4,1],[5,4],[7,3],[8,2],[9,1]]

SELECT basket, sum(qty) AS units
FROM lines
GROUP BY basket;
