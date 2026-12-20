-- Task: Identify items responsible for at least 25 percent of dispatched units
-- Columns: ["item"]
-- Order: any
-- Sample: [[1]]
-- Extended: [[1]]

SELECT item
FROM moves
WHERE units < 0
GROUP BY item
HAVING - sum(units)*4 >= (
    SELECT - sum(units)
    FROM moves
    WHERE units < 0
);
