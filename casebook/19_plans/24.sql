-- Task: Compute the share of open subscriptions on the plus tier to one decimal as a percentage
-- Columns: ["pct"]
-- Order: any
-- Sample: [[66.7]]
-- Extended: [[60.0]]

SELECT round(100.0 * avg(tier = 'plus'), 1) AS pct
FROM subs
WHERE finish IS NULL;
