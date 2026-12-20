-- Task: Compute each paid order's running total in order ID sequence
-- Columns: ["basket","cumulative"]
-- Order: required
-- Sample: [[1,310],[3,650],[5,920]]
-- Extended: [[1,310],[3,650],[5,920],[7,1960]]

SELECT basket, sum(sum(price * qty)) OVER (ORDER BY basket) AS cumulative
FROM lines
JOIN orders ON orders.id = basket
WHERE state = 'paid'
GROUP BY basket
ORDER BY basket;
