-- Task: Find rooms available on night 4
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[4]]
-- Extended: [[2],[4]]

SELECT id
FROM rooms
WHERE id NOT IN (
    SELECT room
    FROM stays
    WHERE cancelled = 0 AND arrival <= 4 AND departure > 4
);
