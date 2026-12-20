-- Task: List all price entries effective exactly on a sale date for that SKU without duplicates
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[3],[8]]
-- Extended: [[1],[3],[8]]

SELECT DISTINCT p.id
FROM prices p
JOIN sales s ON s.sku = p.sku
  AND s.day = p.since;
