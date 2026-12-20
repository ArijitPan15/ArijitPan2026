-- Task: Show request counts in the inclusive trailing ten seconds at each arrival
-- Columns: ["sec","hits"]
-- Order: required
-- Sample: [[1,1],[4,2],[7,3],[8,4],[14,4],[16,4],[26,2],[33,2],[39,2]]
-- Extended: [[1,1],[4,2],[7,3],[8,4],[14,4],[16,4],[26,2],[33,2],[39,2],[42,3],[49,3],[60,1]]

SELECT sec, count(*) OVER (ORDER BY sec RANGE BETWEEN 10 PRECEDING AND CURRENT ROW) AS hits
FROM requests
ORDER BY sec;
