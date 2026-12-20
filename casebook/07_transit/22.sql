-- Task: Return the longest trip per route with ties
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[4]]
-- Extended: [[2],[4]]

SELECT id
FROM trips t
WHERE stop - start = (
    SELECT max(stop - start)
    FROM trips
    WHERE route = t.route
);
