-- Task: Compute average full duration for completed subscriptions by tier to one decimal
-- Columns: ["tier","months"]
-- Order: any
-- Sample: [["basic",2.3],["plus",1.0]]
-- Extended: [["basic",2.3],["plus",2.5]]

SELECT tier, round(avg(finish - start), 1) AS months
FROM subs
WHERE finish IS NOT NULL
GROUP BY tier;
