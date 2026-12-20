-- Task: Count paid months by tier through month 8
-- Columns: ["tier","months"]
-- Order: any
-- Sample: [["basic",10],["plus",13]]
-- Extended: [["basic",11],["plus",18]]

SELECT tier, sum(coalesce(finish, 9)-start) AS months
FROM subs
GROUP BY tier;
