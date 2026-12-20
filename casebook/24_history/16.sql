-- Task: Calculate revenue per SKU from historically priced sales
-- Columns: ["sku","revenue"]
-- Order: any
-- Sample: [["X",410],["Y",235],["Z",460]]
-- Extended: [["Q",120],["X",530],["Y",595],["Z",460]]

WITH ledger AS (
    SELECT s.sku, s.qty, (
        SELECT price
        FROM prices p
        WHERE p.sku = s.sku AND p.since <= s.day ORDER BY since DESC
        LIMIT 1
    ) AS cost
    FROM sales s
)
SELECT sku, sum(qty * cost) AS revenue
FROM ledger
WHERE cost IS NOT NULL
GROUP BY sku;
