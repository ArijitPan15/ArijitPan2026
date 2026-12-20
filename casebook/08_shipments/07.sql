-- Task: List parcels with both pickup and delivery scans
-- Columns: ["parcel"]
-- Order: any
-- Sample: [[1],[2],[4]]
-- Extended: [[1],[2],[3],[4],[6]]

SELECT parcel
FROM scans
WHERE event = 'pickup'
INTERSECT
SELECT parcel
FROM scans
WHERE event = 'delivered';
