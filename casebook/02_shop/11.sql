-- Task: Show paid units and revenue per SKU
-- Columns: ["sku","units","revenue"]
-- Order: any
-- Sample: [["bag",4,240],["mug",3,250],["tea",3,430]]
-- Extended: [["bag",4,240],["mug",3,250],["pot",2,920],["tea",4,550]]

SELECT sku, sum(qty) AS units, sum(qty * price) AS revenue
FROM orders
JOIN lines ON orders.id = basket
WHERE state = 'paid'
GROUP BY sku;
