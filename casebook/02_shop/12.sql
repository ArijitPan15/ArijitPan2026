-- Task: Calculate the weighted unit price across paid sales to two decimals
-- Columns: ["weighted_price"]
-- Order: any
-- Sample: [[92.0]]
-- Extended: [[150.77]]

SELECT round(1.0 * sum(qty * price) / sum(qty), 2) AS weighted_price
FROM lines
JOIN orders ON basket = orders.id
WHERE state = 'paid';
