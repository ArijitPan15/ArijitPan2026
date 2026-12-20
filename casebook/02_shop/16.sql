-- Task: Find paid orders that qualify for free shipping at 300 rupees
-- Columns: ["basket"]
-- Order: any
-- Sample: [[1],[3]]
-- Extended: [[1],[3],[7]]

SELECT basket
FROM orders
JOIN lines ON orders.id = basket
WHERE state = 'paid'
GROUP BY basket
HAVING sum(qty * price) >= 300;
