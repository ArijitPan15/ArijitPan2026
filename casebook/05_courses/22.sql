-- Task: Find attempts beating their topic mean
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[4],[6],[7],[10]]
-- Extended: [[2],[4],[6],[7],[10],[11],[12]]

SELECT id
FROM attempts a
WHERE points > (
    SELECT avg(points)
    FROM attempts
    WHERE topic = a.topic
);
