-- Task: Find price entries that merely repeat the preceding price
-- Columns: ["id"]
-- Order: any
-- Sample: [[7]]
-- Extended: [[7]]

WITH changes AS (
    SELECT id, price, lag(price) OVER (PARTITION BY sku ORDER BY since) AS old
    FROM prices
)
SELECT id
FROM changes
WHERE price = old;
