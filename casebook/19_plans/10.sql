-- Task: List accounts with no active subscription remaining
-- Columns: ["account"]
-- Order: any
-- Sample: [["Bo"],["Tom"]]
-- Extended: [["Ana"],["Tom"]]

SELECT account
FROM subs
GROUP BY account
HAVING count(finish) = count(*);
