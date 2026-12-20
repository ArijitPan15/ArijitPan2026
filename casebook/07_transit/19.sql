-- Task: Identify stops serving as origins for every route
-- Columns: ["origin"]
-- Order: any
-- Sample: [["Lake"],["Mill"]]
-- Extended: [["Lake"],["Mill"],["Park"]]

SELECT origin
FROM trips
GROUP BY origin
HAVING count(DISTINCT route) = (
    SELECT count(DISTINCT route)
    FROM trips
);
