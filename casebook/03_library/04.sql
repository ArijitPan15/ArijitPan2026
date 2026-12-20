-- Task: Find loans with a borrowing period of 14 days or longer
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[4],[6],[7]]
-- Extended: [[3],[4],[6],[7],[8],[9],[10],[11]]

SELECT id
FROM loans
WHERE due - start >= 14;
