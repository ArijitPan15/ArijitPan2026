-- Task: Show the weight of each carrier's heaviest incomplete parcel
-- Columns: ["carrier","heaviest"]
-- Order: any
-- Sample: [["Ace",1200],["Bee",100]]
-- Extended: [["Ace",730],["Bee",100]]

SELECT carrier, max(grams) AS heaviest
FROM parcels
WHERE id NOT IN (
    SELECT parcel
    FROM scans
    WHERE event = 'delivered'
)
GROUP BY carrier;
