-- Task: Identify sales with no price effective yet
-- Columns: ["id"]
-- Order: any
-- Sample: [[2]]
-- Extended: [[2],[9]]

SELECT id
FROM sales s
WHERE NOT EXISTS (
    SELECT 1
    FROM prices p
    WHERE p.sku = s.sku AND p.since <= s.day
);
