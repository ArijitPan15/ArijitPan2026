-- Task: Calculate average fare per onboard minute by route to two decimals
-- Columns: ["route","rate"]
-- Order: any
-- Sample: [["Blue",1.29],["Red",0.87]]
-- Extended: [["Blue",1.28],["Red",0.83]]

SELECT route, round(1.0 * sum(fare) / sum(stop - start), 2) AS rate
FROM trips
GROUP BY route;
