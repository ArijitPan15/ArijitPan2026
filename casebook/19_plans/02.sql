-- Task: Show accounts active in month 3
-- Columns: ["account"]
-- Order: any
-- Sample: [["Ash"],["Uma"]]
-- Extended: [["Ash"],["Uma"],["Ana"]]

SELECT account
FROM subs
WHERE start <= 3 AND coalesce(finish, 9) > 3;
