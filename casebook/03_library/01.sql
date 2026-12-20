-- Task: List nature titles in reverse alphabetical order
-- Columns: ["title"]
-- Order: required
-- Sample: [["Rocks"],["Forest"]]
-- Extended: [["Rocks"],["Forest"],["Clouds"]]

SELECT title
FROM books
WHERE genre = 'nature'
ORDER BY title DESC;
