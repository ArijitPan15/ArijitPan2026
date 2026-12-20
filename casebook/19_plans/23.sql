-- Task: Count endings per month that did not immediately switch to another subscription
-- Columns: ["finish","lapsed"]
-- Order: any
-- Sample: [[3,1],[7,2]]
-- Extended: [[3,1],[7,3]]

SELECT finish, count(*) AS lapsed
FROM subs a
WHERE finish IS NOT NULL AND NOT EXISTS (
    SELECT 1
    FROM subs b
    WHERE b.account = a.account AND b.start = a.finish
)
GROUP BY finish;
