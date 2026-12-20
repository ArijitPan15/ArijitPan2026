-- Task: Show the current balance of every item
-- Columns: ["code","balance"]
-- Order: any
-- Sample: [["Pen",20],["Ink",5],["Pad",11],["Box",0]]
-- Extended: [["Pen",6],["Ink",5],["Pad",0],["Box",0],["Tape",12]]

SELECT code, coalesce(sum(units), 0) AS balance
FROM items i
LEFT JOIN moves m ON item = i.id
GROUP BY i.id;
