-- Task: Calculate the percentage of distinct accounts with repeat subscriptions to one decimal
-- Columns: ["repeat_pct"]
-- Order: any
-- Sample: [[40.0]]
-- Extended: [[42.9]]

SELECT round(100.0 * avg(n > 1), 1) AS repeat_pct
FROM (
    SELECT account, count(*) AS n
    FROM subs
    GROUP BY account
);
