-- Task: List status classes such as 2xx and request counts
-- Columns: ["class","hits"]
-- Order: any
-- Sample: [["2xx",5],["3xx",1],["4xx",1],["5xx",2]]
-- Extended: [["2xx",6],["3xx",1],["4xx",2],["5xx",3]]

SELECT printf('%dxx', status / 100) AS class, count(*) AS hits
FROM requests
GROUP BY class;
