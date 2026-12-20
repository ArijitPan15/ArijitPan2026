-- Task: Return the rolling mean latency of up to three requests to one decimal
-- Columns: ["sec","rolling"]
-- Order: required
-- Sample: [[1,40.0],[4,75.0],[7,54.0],[8,274.0],[14,264.0],[16,270.0],[26,243.3],[33,273.3],[39,293.3]]
-- Extended: [[1,40.0],[4,75.0],[7,54.0],[8,274.0],[14,264.0],[16,270.0],[26,243.3],[33,273.3],[39,293.3],[42,101.7],[49,218.3],[60,241.7]]

SELECT sec, round(avg(ms) OVER (ORDER BY sec ROWS 2 PRECEDING), 1) AS rolling
FROM requests
ORDER BY sec;
