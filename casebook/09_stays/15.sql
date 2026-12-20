-- Task: Find guests who cancelled and also booked successfully
-- Columns: ["guest"]
-- Order: any
-- Sample: [["Alex"]]
-- Extended: [["Alex"]]

SELECT guest
FROM stays
GROUP BY guest
HAVING min(cancelled) <> max(cancelled);
