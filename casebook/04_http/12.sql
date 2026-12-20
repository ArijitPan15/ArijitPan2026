-- Task: Compute the time from first to last request for each client
-- Columns: ["client","span"]
-- Order: any
-- Sample: [["m",38],["w",29]]
-- Extended: [["m",59],["w",45]]

SELECT client, max(sec)-min(sec) AS span
FROM requests
GROUP BY client;
