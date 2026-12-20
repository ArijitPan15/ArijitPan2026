-- Task: Show routes starting at Park with no duplicates
-- Columns: ["route"]
-- Order: any
-- Sample: [["Red"]]
-- Extended: [["Red"],["Blue"]]

SELECT DISTINCT route
FROM trips
WHERE origin = 'Park';
