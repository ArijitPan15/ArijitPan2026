-- Task: Find the minimum and maximum observed prices per SKU
-- Columns: ["sku","cheapest","dearest"]
-- Order: any
-- Sample: [["bag",60,60],["mug",80,90],["pot",500,500],["tea",140,150]]
-- Extended: [["bag",60,60],["cup",30,30],["mug",80,90],["pot",460,500],["tea",120,150]]

SELECT sku, min(price) AS cheapest, max(price) AS dearest
FROM lines
GROUP BY sku;
