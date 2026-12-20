-- Task: Find the last event for each scanned parcel
-- Columns: ["parcel","event"]
-- Order: any
-- Sample: [[1,"delivered"],[2,"delivered"],[3,"failed"],[4,"delivered"]]
-- Extended: [[1,"delivered"],[2,"delivered"],[4,"delivered"],[6,"delivered"],[3,"delivered"],[7,"failed"]]

SELECT parcel, event
FROM scans
WHERE id IN (
    SELECT max(id)
    FROM scans
    GROUP BY parcel
);
