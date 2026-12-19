-- Construct a display label from two columns while handling missing cities.
-- Expected: [["Ada (Kolkata)"],["Ben (Pune)"],["Chitra (Kolkata)"],["Dev (Unknown)"],["Esha (Delhi)"]]

SELECT name || ' (' || COALESCE(city,'Unknown') || ')' FROM customers ORDER BY id;
