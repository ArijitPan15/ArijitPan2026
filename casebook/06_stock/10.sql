-- Task: Find the first dispatch day for each dispatched item
-- Columns: ["item","first_out"]
-- Order: any
-- Sample: [[1,2],[2,2],[3,5]]
-- Extended: [[1,2],[2,2],[3,5]]

SELECT item, min(day) AS first_out
FROM moves
WHERE units < 0
GROUP BY item;
