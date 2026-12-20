-- Task: Show the first scan hour by carrier
-- Columns: ["carrier","first_scan"]
-- Order: any
-- Sample: [["Ace",9],["Bee",1]]
-- Extended: [["Ace",9],["Bee",1],["Sky",30]]

SELECT carrier, min(hour) AS first_scan
FROM scans
JOIN parcels ON parcel = parcels.id
GROUP BY carrier;
