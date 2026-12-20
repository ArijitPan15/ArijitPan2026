-- Task: Find the prices in force at day 5 for all SKUs available then
-- Columns: ["sku","price"]
-- Order: any
-- Sample: [["Y",80],["X",55],["Z",100]]
-- Extended: [["Y",80],["X",55],["Z",100]]

SELECT sku, price
FROM prices p
WHERE since = (
    SELECT max(since)
    FROM prices
    WHERE sku = p.sku AND since <= 5
);
