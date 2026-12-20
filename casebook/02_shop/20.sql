-- Task: Report revenue lost to void orders by SKU
-- Columns: ["sku","lost"]
-- Order: any
-- Sample: [["mug",80]]
-- Extended: [["bag",120],["mug",80]]

SELECT sku, sum(qty * price) AS lost
FROM lines
JOIN orders ON basket = orders.id
WHERE state = 'void'
GROUP BY sku;
