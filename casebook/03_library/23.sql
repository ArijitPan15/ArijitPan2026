-- Task: Report days out per genre through day 50 using elapsed days
-- Columns: ["genre","days_out"]
-- Order: any
-- Sample: [["fiction",46],["nature",40],["travel",16]]
-- Extended: [["fiction",46],["nature",78],["travel",33]]

SELECT genre, sum(coalesce(returned, 50)-start) AS days_out
FROM loans
JOIN books ON books.id = book
GROUP BY genre;
