-- Return unique known cities in sorted order.
-- Expected: [["Delhi"],["Kolkata"],["Pune"]]

SELECT DISTINCT city FROM customers WHERE city IS NOT NULL ORDER BY city;
