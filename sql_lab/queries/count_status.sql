-- Count orders by status.
-- Expected: [["paid",5],["pending",1],["refunded",1]]

SELECT status, COUNT(*) FROM orders GROUP BY status ORDER BY status;
