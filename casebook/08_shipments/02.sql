-- Task: Compute billable kilograms rounded up per parcel
-- Columns: ["kg","id"]
-- Order: any
-- Sample: [[1,1],[1,2],[2,3],[1,4],[1,5]]
-- Extended: [[1,1],[1,2],[2,3],[1,4],[1,5],[2,6],[1,7]]

SELECT (grams + 999) / 1000 AS kg, id
FROM parcels;
