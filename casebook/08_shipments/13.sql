-- Task: Calculate on-time percentage per carrier among completed deliveries to one decimal
-- Columns: ["carrier","pct"]
-- Order: any
-- Sample: [["Ace",100.0],["Bee",50.0]]
-- Extended: [["Ace",50.0],["Bee",50.0],["Sky",100.0]]

SELECT carrier, round(avg(hour <= promise)*100, 1) AS pct
FROM parcels
JOIN scans ON parcels.id = parcel
WHERE event = 'delivered'
GROUP BY carrier;
