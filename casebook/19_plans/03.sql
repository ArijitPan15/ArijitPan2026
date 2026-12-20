-- Task: Calculate recurring fees in month 6
-- Columns: ["monthly_fees"]
-- Order: any
-- Sample: [[950]]
-- Extended: [[1180]]

SELECT sum(fee) AS monthly_fees
FROM subs
WHERE 6 BETWEEN start AND coalesce(finish, 9)-1;
