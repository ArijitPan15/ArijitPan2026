-- Task: Find rooms free for the entire interval from day 3 to checkout on day 6
-- Columns: ["id"]
-- Order: any
-- Sample: [[4]]
-- Extended: [[4]]

SELECT id
FROM rooms
WHERE id NOT IN (
    SELECT room
    FROM stays
    WHERE cancelled = 0 AND arrival < 6 AND departure > 3
);
