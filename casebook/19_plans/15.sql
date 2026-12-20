-- Task: Show active month 8 accounts and their annualized fees
-- Columns: ["account","annualized"]
-- Order: any
-- Sample: [["Uma",2760],["Ash",3000],["Wei",1440]]
-- Extended: [["Uma",2760],["Ash",3000],["Wei",1440],["Bo",3240],["Mel",1440]]

SELECT account, fee * 12 AS annualized
FROM subs
WHERE start <= 8
  AND coalesce(finish, 9) > 8;
