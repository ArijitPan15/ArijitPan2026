-- Task: Show stock at the close of day 2 for all items
-- Columns: ["code","closing"]
-- Order: any
-- Sample: [["Pen",30],["Ink",2],["Pad",12],["Box",0]]
-- Extended: [["Pen",30],["Ink",2],["Pad",12],["Box",0],["Tape",0]]

SELECT code, coalesce(sum(units), 0) AS closing
FROM items i
LEFT JOIN moves m ON item = i.id
  AND day <= 2
GROUP BY i.id;
