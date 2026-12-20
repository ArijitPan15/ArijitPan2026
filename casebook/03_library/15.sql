-- Task: Find readers of both fiction and travel books
-- Columns: ["reader"]
-- Order: any
-- Sample: [["Ren"]]
-- Extended: [["Di"],["Ren"]]

SELECT reader
FROM books
JOIN loans ON books.id = book
WHERE genre IN ('fiction', 'travel')
GROUP BY reader
HAVING count(DISTINCT genre) = 2;
