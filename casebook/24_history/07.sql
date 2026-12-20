-- Task: Count the number of distinct listed prices per SKU
-- Columns: ["sku","levels"]
-- Order: any
-- Sample: [["X",3],["Y",2],["Z",2]]
-- Extended: [["Q",1],["X",4],["Y",3],["Z",2]]

SELECT sku, count(DISTINCT price) AS levels
FROM prices
GROUP BY sku;
