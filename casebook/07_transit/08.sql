-- Task: List all stops that appear as an origin or destination
-- Columns: ["station"]
-- Order: any
-- Sample: [["Lake"],["Mill"],["Park"]]
-- Extended: [["Lake"],["Mill"],["Park"]]

SELECT origin AS station
FROM trips
UNION
SELECT dest
FROM trips;
