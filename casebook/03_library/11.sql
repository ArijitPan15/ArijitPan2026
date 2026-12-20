-- Task: Find genres with two or more catalogue copies
-- Columns: ["genre"]
-- Order: any
-- Sample: [["nature"],["travel"]]
-- Extended: [["nature"],["travel"]]

SELECT genre
FROM books
GROUP BY genre
HAVING count(*) >= 2;
