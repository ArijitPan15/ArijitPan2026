-- Task: Report distinct buyer counts by variant and device including empty buyer groups
-- Columns: ["variant","device","buyers"]
-- Order: any
-- Sample: [["A","desktop",0],["A","phone",1],["B","desktop",1],["B","phone",1]]
-- Extended: [["A","desktop",0],["A","phone",2],["B","desktop",2],["B","phone",2]]

SELECT variant, device, count(DISTINCT member) AS buyers
FROM members m
LEFT JOIN actions ON m.id = member
  AND event = 'buy'
GROUP BY variant, device;
