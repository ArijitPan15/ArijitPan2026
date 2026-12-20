-- Task: Return paid line totals after a 10 percent discount on quantities above one
-- Columns: ["id","discounted"]
-- Order: any
-- Sample: [[1,144.0],[2,150.0],[4,252.0],[5,60.0],[7,162.0],[8,90.0]]
-- Extended: [[1,144.0],[2,150.0],[4,252.0],[5,60.0],[7,162.0],[8,90.0],[9,120.0],[10,828.0]]

SELECT l.id, qty * price * CASE WHEN qty > 1 THEN 90 ELSE 100 END / 100.0 AS discounted
FROM lines l
JOIN orders o ON o.id = basket
WHERE state = 'paid';
