-- Task: Find SKUs in drafts that have no paid sales
-- Columns: ["sku"]
-- Order: any
-- Sample: [["pot"]]
-- Extended: [["cup"]]

SELECT sku
FROM lines
JOIN orders ON basket = orders.id
WHERE state = 'draft'
EXCEPT
SELECT sku
FROM lines
JOIN orders ON basket = orders.id
WHERE state = 'paid';
