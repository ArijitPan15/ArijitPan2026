-- Task: Return the latest price per SKU
-- Columns: ["sku","price"]
-- Order: any
-- Sample: [["X",45],["Y",75],["Z",120]]
-- Extended: [["Z",120],["X",60],["Q",40],["Y",90]]

SELECT sku, price
FROM prices p
WHERE since = (
    SELECT max(since)
    FROM prices
    WHERE sku = p.sku
);
