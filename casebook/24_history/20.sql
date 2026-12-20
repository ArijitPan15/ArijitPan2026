-- Task: Find sales made strictly below the all-time peak price for the same SKU
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[5],[6],[8]]
-- Extended: [[1],[3],[4],[5],[6],[8]]

SELECT s.id
FROM sales s
WHERE (
    SELECT price
    FROM prices p
    WHERE p.sku = s.sku AND p.since <= s.day ORDER BY since DESC
    LIMIT 1
) < (
    SELECT max(price)
    FROM prices
    WHERE sku = s.sku
);
