-- Task: Report each paid line's percentage of its basket to one decimal
-- Columns: ["id","pct"]
-- Order: any
-- Sample: [[1,51.6],[2,48.4],[4,82.4],[5,17.6],[7,66.7],[8,33.3]]
-- Extended: [[1,51.6],[2,48.4],[4,82.4],[5,17.6],[7,66.7],[8,33.3],[9,11.5],[10,88.5]]

SELECT l.id, round(100.0 * price * qty / sum(price * qty) OVER (PARTITION BY basket), 1) AS pct
FROM lines l
JOIN orders ON orders.id = basket
WHERE state = 'paid';
