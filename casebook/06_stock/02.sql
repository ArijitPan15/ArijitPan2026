-- Task: Show SKUs costing at least 20 in decreasing cost order
-- Columns: ["code"]
-- Order: required
-- Sample: [["Ink"],["Box"],["Pad"]]
-- Extended: [["Ink"],["Box"],["Pad"]]

SELECT code
FROM items
WHERE cost >= 20
ORDER BY cost DESC, code;
