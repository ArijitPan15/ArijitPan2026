-- Task: Return unique cards per boarding stop as counts
-- Columns: ["origin","passengers"]
-- Order: any
-- Sample: [["Lake",3],["Mill",2],["Park",3]]
-- Extended: [["Lake",3],["Mill",2],["Park",3]]

SELECT origin, count(DISTINCT card) AS passengers
FROM trips
GROUP BY origin;
