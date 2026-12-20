-- Task: Compute total GET response bytes per client
-- Columns: ["client","traffic"]
-- Order: any
-- Sample: [["m",1015],["w",1060]]
-- Extended: [["m",1285],["w",1160]]

SELECT client, sum(bytes) AS traffic
FROM requests
WHERE verb = 'GET'
GROUP BY client;
