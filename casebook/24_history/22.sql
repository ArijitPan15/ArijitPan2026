-- Task: Compute the first to latest price difference per SKU as latest minus first
-- Columns: ["sku","difference"]
-- Order: any
-- Sample: [["X",-5],["Y",-5],["Z",20]]
-- Extended: [["Q",0],["X",10],["Y",10],["Z",20]]

SELECT DISTINCT sku, first_value(price) OVER (PARTITION BY sku ORDER BY since DESC)-first_value(price) OVER (PARTITION BY sku ORDER BY since) AS difference
FROM prices;
