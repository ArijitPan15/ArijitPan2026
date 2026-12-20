-- Task: List new historical highs excluding each SKU's initial price
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[8]]
-- Extended: [[3],[9],[11],[8]]

WITH history AS (
    SELECT id, price, max(price) OVER (PARTITION BY sku ORDER BY since ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS prior_peak
    FROM prices
)
SELECT id
FROM history
WHERE price > prior_peak;
