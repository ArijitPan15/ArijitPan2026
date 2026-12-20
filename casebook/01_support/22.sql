-- Task: Find resolved tickets slower than the overall mean turnaround
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[7]]
-- Extended: [[1],[2],[7]]

SELECT id
FROM tickets
WHERE finish - opened > (
    SELECT avg(finish - opened)
    FROM tickets
);
