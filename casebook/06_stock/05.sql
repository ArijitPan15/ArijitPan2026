-- Task: Find items whose current balance equals the minimum
-- Columns: ["code"]
-- Order: any
-- Sample: [["Ink"]]
-- Extended: [["Ink"]]

SELECT code
FROM items i
JOIN moves ON item = i.id
GROUP BY i.id
HAVING sum(units) = minimum;
