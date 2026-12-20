-- Task: Compute the average ticket price paid per booked seat to two decimals
-- Columns: ["mean_ticket"]
-- Order: any
-- Sample: [[190.0]]
-- Extended: [[195.0]]

SELECT round(avg(price), 2) AS mean_ticket
FROM seats
WHERE customer IS NOT NULL;
