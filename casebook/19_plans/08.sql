-- Task: Identify consecutive plans where the fee rose at an immediate switch
-- Columns: ["account","increase"]
-- Order: any
-- Sample: [["Ash",150]]
-- Extended: [["Ash",150]]

SELECT a.account, b.fee - a.fee AS increase
FROM subs a
JOIN subs b ON a.account = b.account
  AND a.finish = b.start
WHERE b.fee > a.fee;
