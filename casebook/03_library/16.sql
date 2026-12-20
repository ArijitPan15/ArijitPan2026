-- Task: Identify readers with only completed loans
-- Columns: ["reader"]
-- Order: any
-- Sample: [["Max"],["Ren"]]
-- Extended: [["Max"]]

SELECT reader
FROM loans
GROUP BY reader
HAVING count(returned) = count(*);
