-- Task: Calculate GET revalidation percentage per path using status 304 to one decimal
-- Columns: ["path","revalidated"]
-- Order: any
-- Sample: [["/books",33.3],["/books/4",0.0],["/users",0.0]]
-- Extended: [["/books",33.3],["/books/4",0.0],["/users",0.0]]

SELECT path, round(avg(status = 304)*100, 1) AS revalidated
FROM requests
WHERE verb = 'GET'
GROUP BY path;
