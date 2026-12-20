-- Task: Identify readers who borrowed the same copy more than once
-- Columns: ["reader","book","times"]
-- Order: any
-- Sample: [["Di",1,2]]
-- Extended: [["Di",1,2]]

SELECT reader, book, count(*) AS times
FROM loans
GROUP BY reader, book
HAVING count(*) > 1;
