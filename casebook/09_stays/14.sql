-- Task: Show revenue per sold room kind
-- Columns: ["kind","sales"]
-- Order: any
-- Sample: [["suite",8000],["twin",9200]]
-- Extended: [["single",1800],["suite",9450],["twin",9200]]

SELECT kind, sum(rate * (departure - arrival)) AS sales
FROM rooms
JOIN stays ON rooms.id = room
WHERE cancelled = 0
GROUP BY kind;
