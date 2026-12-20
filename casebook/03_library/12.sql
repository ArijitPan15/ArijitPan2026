-- Task: Calculate average completed loan duration per book to one decimal
-- Columns: ["book","days"]
-- Order: any
-- Sample: [[1,13.5],[2,8.0],[4,10.0]]
-- Extended: [[1,13.5],[2,8.0],[4,10.0],[6,9.0]]

SELECT book, round(avg(returned - start), 1) AS days
FROM loans
WHERE returned IS NOT NULL
GROUP BY book;
