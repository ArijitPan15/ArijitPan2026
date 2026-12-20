-- Task: Count members by device and variant
-- Columns: ["variant","device","people"]
-- Order: any
-- Sample: [["A","desktop",2],["A","phone",2],["B","desktop",2],["B","phone",2]]
-- Extended: [["A","desktop",2],["A","phone",3],["B","desktop",2],["B","phone",3]]

SELECT variant, device, count(*) AS people
FROM members
GROUP BY variant, device;
