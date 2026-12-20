-- Task: Count outstanding parcels by carrier, including zero counts
-- Columns: ["carrier","pending"]
-- Order: any
-- Sample: [["Ace",1],["Bee",1]]
-- Extended: [["Ace",1],["Bee",1],["Sky",0]]

SELECT carrier, count(*)-count(s.id) AS pending
FROM parcels p
LEFT JOIN scans s ON parcel = p.id
  AND event = 'delivered'
GROUP BY carrier;
