-- Task: Count distinct borrowers per genre
-- Columns: ["genre","people"]
-- Order: any
-- Sample: [["fiction",2],["nature",2],["travel",2]]
-- Extended: [["fiction",2],["nature",4],["travel",4]]

SELECT genre, count(DISTINCT reader) AS people
FROM books
JOIN loans ON book = books.id
GROUP BY genre;
