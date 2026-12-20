-- Task: Show reader names and titles currently checked out
-- Columns: ["reader","title"]
-- Order: any
-- Sample: [["Di","Forest"],["Di","Tides"],["Joy","Maps"]]
-- Extended: [["Di","Forest"],["Di","Tides"],["Joy","Maps"],["Ren","Clouds"],["Joy","Rocks"],["Di","Atlas"]]

SELECT reader, title
FROM books
JOIN loans ON books.id = book
WHERE returned IS NULL;
