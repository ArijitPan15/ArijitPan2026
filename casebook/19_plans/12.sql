-- Task: Calculate total billed amount by account through month 8
-- Columns: ["account","billed"]
-- Order: any
-- Sample: [["Ash",1550],["Bo",200],["Tom",250],["Uma",1610],["Wei",560]]
-- Extended: [["Ana",920],["Ash",1550],["Bo",470],["Mel",120],["Tom",250],["Uma",1610],["Wei",560]]

SELECT account, sum((coalesce(finish, 9)-start)*fee) AS billed
FROM subs
GROUP BY account;
