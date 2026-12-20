-- Task: Identify SKUs with multiple listed prices
-- Columns: ["sku"]
-- Order: any
-- Sample: [["mug"],["tea"]]
-- Extended: [["mug"],["pot"],["tea"]]

SELECT sku
FROM lines
GROUP BY sku
HAVING min(price) <> max(price);
