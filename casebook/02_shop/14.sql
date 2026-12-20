-- Task: List unordered SKU pairs bought together and their paid basket counts
-- Columns: ["first","second","times"]
-- Order: any
-- Sample: [["bag","mug",1],["bag","tea",1],["mug","tea",1]]
-- Extended: [["bag","mug",1],["bag","tea",1],["mug","tea",1],["pot","tea",1]]

SELECT a.sku AS first, b.sku AS second, count(*) AS times
FROM lines a
JOIN lines b ON a.basket = b.basket
  AND a.sku < b.sku
JOIN orders o ON o.id = a.basket
WHERE o.state = 'paid'
GROUP BY a.sku, b.sku;
