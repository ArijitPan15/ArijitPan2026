-- Task: Find the first effective day for each SKU
-- Columns: ["sku","first_day"]
-- Order: any
-- Sample: [["X",1],["Y",2],["Z",5]]
-- Extended: [["Q",11],["X",1],["Y",2],["Z",5]]

SELECT sku, min(since) AS first_day
FROM prices
GROUP BY sku;
