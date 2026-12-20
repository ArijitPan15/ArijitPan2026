-- Task: Find lines worth at least 150 rupees
-- Columns: ["id","value"]
-- Order: any
-- Sample: [[1,160],[2,150],[3,500],[4,280],[7,180]]
-- Extended: [[1,160],[2,150],[3,500],[4,280],[7,180],[10,920]]

SELECT id, qty * price AS value
FROM lines
WHERE qty * price >= 150;
