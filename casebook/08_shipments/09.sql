-- Task: Calculate the time between pickup and delivery for completed parcels
-- Columns: ["parcel","hours"]
-- Order: any
-- Sample: [[1,19],[2,35],[4,14]]
-- Extended: [[1,19],[2,35],[3,36],[4,14],[6,18]]

SELECT a.parcel, b.hour - a.hour AS hours
FROM scans a
JOIN scans b ON a.parcel = b.parcel
WHERE a.event = 'pickup' AND b.event = 'delivered';
