-- Task: Find parcels with no tracking scans
-- Columns: ["id"]
-- Order: any
-- Sample: [[5]]
-- Extended: [[5]]

SELECT id
FROM parcels
WHERE id NOT IN (
    SELECT parcel
    FROM scans
);
