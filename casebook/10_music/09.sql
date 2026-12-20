-- Task: Report the most frequently attempted track with ties
-- Columns: ["track","starts"]
-- Order: any
-- Sample: [[1,4]]
-- Extended: [[1,4],[2,4]]

SELECT track, count(*) AS starts
FROM plays
GROUP BY track
HAVING count(*) = (
    SELECT max(n)
    FROM (
        SELECT count(*) AS n
        FROM plays
        GROUP BY track
    )
);
