-- Task: Return minimum, mean to one decimal and maximum duration per path
-- Columns: ["path","fastest","mean","slowest"]
-- Order: any
-- Sample: [["/books",12,190.4,620],["/books/4",30,30.0,30],["/users",80,290.0,700]]
-- Extended: [["/books",12,190.4,620],["/books/4",30,37.5,45],["/users",80,310.0,700]]

SELECT path, min(ms) AS fastest, round(avg(ms), 1) AS mean, max(ms) AS slowest
FROM requests
GROUP BY path;
