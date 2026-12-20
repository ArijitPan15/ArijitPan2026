-- Task: Measure hours late for deliveries missing their promise
-- Columns: ["parcel","late"]
-- Order: any
-- Sample: [[2,4]]
-- Extended: [[2,4],[3,21]]

SELECT parcel, hour - promise AS late
FROM scans
JOIN parcels ON parcel = parcels.id
WHERE event = 'delivered' AND hour > promise;
