-- Task: Return the maximum price spread by SKU
-- Columns: ["sku","spread"]
-- Order: any
-- Sample: [["X",10],["Y",5],["Z",20]]
-- Extended: [["Q",0],["X",15],["Y",15],["Z",20]]

SELECT sku, max(price)-min(price) AS spread
FROM prices
GROUP BY sku;
