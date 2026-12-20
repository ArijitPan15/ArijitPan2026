-- Task: Calculate cumulative transferred bytes by second
-- Columns: ["sec","running_bytes"]
-- Order: required
-- Sample: [[1,400],[4,460],[7,460],[8,580],[14,1110],[16,1185],[26,1285],[33,1695],[39,2235]]
-- Extended: [[1,400],[4,460],[7,460],[8,580],[14,1110],[16,1185],[26,1285],[33,1695],[39,2235],[42,2505],[49,2605],[60,2675]]

SELECT sec, sum(bytes) OVER (ORDER BY sec) AS running_bytes
FROM requests
ORDER BY sec;
