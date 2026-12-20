-- Task: Find clients responsible for over half of all server errors
-- Columns: ["client"]
-- Order: any
-- Sample: [["w"]]
-- Extended: [["w"]]

SELECT client
FROM requests
WHERE status >= 500
GROUP BY client
HAVING count(*)*2 > (
    SELECT count(*)
    FROM requests
    WHERE status >= 500
);
