-- Task: Identify accounts present in month 2 and absent in month 5
-- Columns: ["account"]
-- Order: any
-- Sample: [["Wei"]]
-- Extended: [["Wei"]]

SELECT account
FROM subs
WHERE start <= 2 AND coalesce(finish, 9) > 2
EXCEPT
SELECT account
FROM subs
WHERE start <= 5
  AND coalesce(finish, 9) > 5;
