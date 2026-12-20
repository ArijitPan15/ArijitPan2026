-- Task: Find the account with the greatest billed amount to date including ties
-- Columns: ["account"]
-- Order: any
-- Sample: [["Uma"]]
-- Extended: [["Uma"]]

WITH totals AS (
    SELECT account, sum(fee * (coalesce(finish, 9)-start)) AS amount
    FROM subs
    GROUP BY account
)
SELECT account
FROM totals
WHERE amount = (
    SELECT max(amount)
    FROM totals
);
