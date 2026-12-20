-- Task: Find clients with both read and write requests
-- Columns: ["client"]
-- Order: any
-- Sample: [["w"]]
-- Extended: [["m"],["w"]]

SELECT client
FROM requests
GROUP BY client
HAVING count(DISTINCT verb) > 1;
