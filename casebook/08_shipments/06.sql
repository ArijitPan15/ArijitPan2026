-- Task: Find parcels visiting a hub more than once
-- Columns: ["parcel"]
-- Order: any
-- Sample: [[2]]
-- Extended: [[2]]

SELECT parcel
FROM scans
WHERE event = 'hub'
GROUP BY parcel
HAVING count(*) > 1;
