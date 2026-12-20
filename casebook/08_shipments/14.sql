-- Task: List parcels with failed attempts and no subsequent delivery
-- Columns: ["parcel"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[7]]

SELECT DISTINCT parcel
FROM scans s
WHERE event = 'failed' AND NOT EXISTS (
    SELECT 1
    FROM scans d
    WHERE d.parcel = s.parcel AND d.event = 'delivered' AND d.hour > s.hour
);
