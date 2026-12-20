-- Task: List confirmed arrivals on day 4
-- Columns: ["guest","room"]
-- Order: any
-- Sample: [["Adi",1]]
-- Extended: [["Adi",1],["Bea",5]]

SELECT guest, room
FROM stays
WHERE arrival = 4
  AND cancelled = 0;
