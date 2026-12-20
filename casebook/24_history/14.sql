-- Task: Find the number of days since the effective price began for each priced sale
-- Columns: ["id","age"]
-- Order: any
-- Sample: [[1,0],[3,1],[4,0],[5,1],[6,1],[7,0],[8,1]]
-- Extended: [[1,0],[3,1],[4,0],[5,1],[6,1],[7,0],[8,1],[10,1],[11,3],[12,2]]

SELECT s.id, s.day - max(p.since) AS age
FROM sales s
JOIN prices p ON s.sku = p.sku
  AND p.since <= s.day
GROUP BY s.id, s.day;
