-- Task: Calculate total paid revenue
-- Columns: ["revenue"]
-- Order: any
-- Sample: [[920]]
-- Extended: [[1960]]

SELECT sum(price * qty) AS revenue
FROM orders
JOIN lines ON orders.id = basket
WHERE state = 'paid';
