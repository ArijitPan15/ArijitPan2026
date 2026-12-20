-- Task: List the earliest promised parcel per carrier with ties
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[3]]
-- Extended: [[1],[3],[6]]

SELECT id
FROM parcels p
WHERE promise = (
    SELECT min(promise)
    FROM parcels
    WHERE carrier = p.carrier
);
