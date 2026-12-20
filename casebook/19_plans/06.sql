-- Task: Find each customer's first join month
-- Columns: ["account","joined"]
-- Order: any
-- Sample: [["Ash",1],["Bo",5],["Tom",6],["Uma",2],["Wei",1]]
-- Extended: [["Ana",3],["Ash",1],["Bo",5],["Mel",8],["Tom",6],["Uma",2],["Wei",1]]

SELECT account, min(start) AS joined
FROM subs
GROUP BY account;
