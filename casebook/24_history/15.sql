-- Task: Calculate each priced sale's value using half-open intervals
-- Columns: ["id","amount"]
-- Order: any
-- Sample: [[1,100],[3,160],[4,220],[5,100],[6,90],[7,360],[8,75]]
-- Extended: [[1,100],[3,160],[4,220],[5,100],[6,90],[7,360],[8,75],[10,120],[11,120],[12,360]]

WITH spans AS (
    SELECT sku, since, price, lead(since) OVER (PARTITION BY sku ORDER BY since) AS stop
    FROM prices
)
SELECT s.id, s.qty * p.price AS amount
FROM sales s
JOIN spans p ON s.sku = p.sku
  AND s.day >= p.since
  AND (s.day < p.stop OR p.stop IS NULL);
