-- Task: Find the largest single dispatch per dispatched SKU
-- Columns: ["item","largest"]
-- Order: any
-- Sample: [[1,25],[2,4],[3,1]]
-- Extended: [[1,25],[2,4],[3,11]]

SELECT item, abs(min(units)) AS largest
FROM moves
WHERE units < 0
GROUP BY item;
