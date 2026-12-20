-- Task: Compute the value of holding each item's minimum stock
-- Columns: ["code","buffer_cost"]
-- Order: any
-- Sample: [["Pen",50],["Ink",400],["Pad",160],["Box",100]]
-- Extended: [["Pen",50],["Ink",400],["Pad",160],["Box",100],["Tape",60]]

SELECT code, cost * minimum AS buffer_cost
FROM items;
