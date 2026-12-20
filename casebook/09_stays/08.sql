-- Task: Find total bed capacity by room kind
-- Columns: ["kind","capacity"]
-- Order: any
-- Sample: [["single",1],["suite",4],["twin",4]]
-- Extended: [["single",1],["suite",7],["twin",4]]

SELECT kind, sum(beds) AS capacity
FROM rooms
GROUP BY kind;
