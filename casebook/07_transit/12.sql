-- Task: Count rides between each pair of stops regardless of direction
-- Columns: ["a","b","rides"]
-- Order: any
-- Sample: [["Lake","Mill",1],["Lake","Park",4],["Mill","Park",3]]
-- Extended: [["Lake","Mill",1],["Lake","Park",4],["Mill","Park",6]]

SELECT min(origin, dest) AS a, max(origin, dest) AS b, count(*) AS rides
FROM trips
GROUP BY a, b;
