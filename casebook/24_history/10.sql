-- Task: Find SKUs that had both an increase and a decrease
-- Columns: ["sku"]
-- Order: any
-- Sample: [["X"]]
-- Extended: [["X"],["Y"]]

WITH changes AS (
    SELECT sku, price - lag(price) OVER (PARTITION BY sku ORDER BY since) AS change
    FROM prices
)
SELECT sku
FROM changes
GROUP BY sku
HAVING min(change) < 0 AND max(change) > 0;
