-- Task: Show the units needed to bring understocked items back to minimum
-- Columns: ["code","needed"]
-- Order: any
-- Sample: [["Box",4]]
-- Extended: [["Pen",4],["Pad",8],["Box",4]]

SELECT code, minimum - coalesce(sum(units), 0) AS needed
FROM items i
LEFT JOIN moves ON item = i.id
GROUP BY i.id
HAVING needed > 0;
