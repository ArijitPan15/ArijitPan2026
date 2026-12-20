-- Task: Find all titles available for a new loan
-- Columns: ["title"]
-- Order: any
-- Sample: [["Rocks"],["Atlas"]]
-- Extended: [["Islands"]]

SELECT title
FROM books
WHERE id NOT IN (
    SELECT book
    FROM loans
    WHERE returned IS NULL
);
