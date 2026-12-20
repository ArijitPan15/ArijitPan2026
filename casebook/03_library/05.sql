-- Task: List copies never borrowed
-- Columns: ["title"]
-- Order: any
-- Sample: [["Atlas"]]
-- Extended: []

SELECT title
FROM books b
WHERE NOT EXISTS (
    SELECT 1
    FROM loans
    WHERE book = b.id
);
