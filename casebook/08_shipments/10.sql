-- Task: Find delivered parcels bypassing hubs
-- Columns: ["parcel"]
-- Order: any
-- Sample: [[4]]
-- Extended: [[3],[4],[6]]

SELECT parcel
FROM scans
WHERE event = 'delivered'
EXCEPT
SELECT parcel
FROM scans
WHERE event = 'hub';
