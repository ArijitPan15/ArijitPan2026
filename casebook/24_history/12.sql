-- Task: Show the effective price for every sale including unpriced sales
-- Columns: ["id","unit_price"]
-- Order: any
-- Sample: [[1,50],[2,null],[3,80],[4,55],[5,100],[6,45],[7,120],[8,75]]
-- Extended: [[1,50],[2,null],[3,80],[4,55],[5,100],[6,45],[7,120],[8,75],[9,null],[10,40],[11,60],[12,90]]

SELECT s.id, (
    SELECT price
    FROM prices p
    WHERE p.sku = s.sku AND p.since <= s.day ORDER BY p.since DESC
    LIMIT 1
) AS unit_price
FROM sales s;
