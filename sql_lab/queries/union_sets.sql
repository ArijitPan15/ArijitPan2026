-- Combine Kolkata and Pune customer names without duplicates.
-- Expected: [["Ada"],["Ben"],["Chitra"]]

SELECT name FROM customers WHERE city='Kolkata' UNION SELECT name FROM customers WHERE city='Pune' ORDER BY name;
