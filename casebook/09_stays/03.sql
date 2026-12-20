-- Task: Return cancelled room nights
-- Columns: ["lost_nights"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[6]]

SELECT sum(departure - arrival) AS lost_nights
FROM stays
WHERE cancelled = 1;
