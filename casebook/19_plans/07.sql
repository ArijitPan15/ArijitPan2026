-- Task: Show accounts that have used two distinct tiers
-- Columns: ["account"]
-- Order: any
-- Sample: [["Ash"]]
-- Extended: [["Ash"],["Bo"]]

SELECT account
FROM subs
GROUP BY account
HAVING count(DISTINCT tier) = 2;
