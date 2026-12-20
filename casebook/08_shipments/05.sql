-- Task: List all scans in the first twelve hours, earliest first
-- Columns: ["parcel","event"]
-- Order: required
-- Sample: [[1,"pickup"],[2,"pickup"],[2,"hub"],[1,"hub"],[3,"pickup"],[2,"hub"]]
-- Extended: [[1,"pickup"],[2,"pickup"],[2,"hub"],[1,"hub"],[3,"pickup"],[2,"hub"]]

SELECT parcel, event
FROM scans
WHERE hour < 12
ORDER BY hour, id;
