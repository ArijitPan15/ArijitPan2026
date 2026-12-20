-- Task: Calculate mean paid order value rounded to two decimals
-- Columns: ["average_value"]
-- Order: any
-- Sample: [[306.67]]
-- Extended: [[490.0]]

SELECT round(avg(total), 2) AS average_value
FROM (
    SELECT sum(qty * price) AS total
    FROM lines
    JOIN orders ON basket = orders.id
    WHERE state = 'paid'
    GROUP BY basket
);
