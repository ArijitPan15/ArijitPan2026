-- Task: Identify members converting on assignment day
-- Columns: ["member"]
-- Order: any
-- Sample: [[4]]
-- Extended: [[4]]

SELECT DISTINCT member
FROM actions
WHERE event = 'buy' AND day = 0;
