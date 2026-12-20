-- Task: Show average price across distinct listings per SKU to two decimals counting repeated values once
-- Columns: ["sku","mean"]
-- Order: any
-- Sample: [["X",50.0],["Y",77.5],["Z",110.0]]
-- Extended: [["Q",40.0],["X",52.5],["Y",81.67],["Z",110.0]]

SELECT sku, round(avg(DISTINCT price), 2) AS mean
FROM prices
GROUP BY sku;
