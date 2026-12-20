-- Task: Find cards returning to their first origin at the end of their day
-- Columns: ["card"]
-- Order: any
-- Sample: [["A"],["C"]]
-- Extended: [["A"]]

SELECT card
FROM trips t
WHERE start = (
    SELECT min(start)
    FROM trips
    WHERE card = t.card
) AND origin = (
    SELECT dest
    FROM trips
    WHERE card = t.card ORDER BY start DESC
    LIMIT 1
);
