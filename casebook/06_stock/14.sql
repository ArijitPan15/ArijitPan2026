-- Task: Return the first posting below minimum per item that dropped below it
-- Columns: ["item","first_low"]
-- Order: any
-- Sample: [[1,6],[2,5]]
-- Extended: [[1,6],[2,5],[3,11]]

WITH ledger AS (
    SELECT m.id, item, sum(units) OVER (PARTITION BY item ORDER BY m.id) AS stock, minimum
    FROM moves m
    JOIN items i ON i.id = item
)
SELECT item, min(id) AS first_low
FROM ledger
WHERE stock < minimum
GROUP BY item;
