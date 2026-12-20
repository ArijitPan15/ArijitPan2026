-- Task: List orders with no items
-- Columns: ["id"]
-- Order: any
-- Sample: [[6]]
-- Extended: [[6]]

SELECT id
FROM orders
WHERE id NOT IN (
    SELECT basket
    FROM lines
);
