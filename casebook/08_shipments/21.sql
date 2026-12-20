-- Task: Return parcels past due and undelivered at hour 37
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[3]]
-- Extended: [[2],[3]]

SELECT id
FROM parcels
WHERE promise < 37 AND id NOT IN (
    SELECT parcel
    FROM scans
    WHERE event = 'delivered' AND hour <= 37
);
