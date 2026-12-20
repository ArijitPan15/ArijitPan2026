-- Task: Find paid baskets containing both tea and a mug
-- Columns: ["basket"]
-- Order: any
-- Sample: [[1]]
-- Extended: [[1]]

SELECT basket
FROM lines
JOIN orders ON basket = orders.id
WHERE state = 'paid' AND sku IN ('tea', 'mug')
GROUP BY basket
HAVING count(DISTINCT sku) = 2;
