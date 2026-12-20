-- Task: Find units sold per SKU in its first three listed days, including zeros
-- Columns: ["sku","units"]
-- Order: any
-- Sample: [["X",2],["Y",2],["Z",1]]
-- Extended: [["Q",3],["X",2],["Y",2],["Z",1]]

SELECT f.sku, coalesce(sum(qty), 0) AS units
FROM (
    SELECT sku, min(since) AS day_one
    FROM prices
    GROUP BY sku
) f
LEFT JOIN sales s ON f.sku = s.sku
  AND s.day BETWEEN day_one
  AND day_one + 2
GROUP BY f.sku;
