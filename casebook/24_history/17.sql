-- Task: List price rows that never applied to a sale
-- Columns: ["id"]
-- Order: any
-- Sample: [[5]]
-- Extended: [[5]]

WITH matched AS (
    SELECT (
        SELECT id
        FROM prices p
        WHERE p.sku = s.sku AND p.since <= s.day ORDER BY since DESC
        LIMIT 1
    ) AS price_id
    FROM sales s
)
SELECT id
FROM prices
EXCEPT
SELECT price_id
FROM matched;
