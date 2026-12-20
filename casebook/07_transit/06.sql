-- Task: Compute collected fares per route
-- Columns: ["route","revenue"]
-- Order: any
-- Sample: [["Blue",90],["Red",130]]
-- Extended: [["Blue",120],["Red",175]]

SELECT route, sum(fare) AS revenue
FROM trips
GROUP BY route;
