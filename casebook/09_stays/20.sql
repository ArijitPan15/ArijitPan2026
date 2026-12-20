-- Task: Compute booked nights in the first five nights after clipping each confirmed stay
-- Columns: ["nights"]
-- Order: any
-- Sample: [[9]]
-- Extended: [[10]]

SELECT sum(max(0, min(6, departure)-max(1, arrival))) AS nights
FROM stays
WHERE cancelled = 0;
