-- Task: Convert each valid reading to Fahrenheit rounded to one decimal
-- Columns: ["id","fahrenheit"]
-- Order: any
-- Sample: [[1,53.6],[2,59.0],[3,57.2],[5,59.0],[6,77.0],[7,46.4],[8,78.8],[10,69.8]]
-- Extended: [[1,53.6],[2,59.0],[3,57.2],[5,59.0],[6,77.0],[7,46.4],[8,78.8],[10,69.8],[11,28.4],[12,69.8],[13,59.0],[14,60.8]]

SELECT id, round(32 + temp * 1.8, 1) AS fahrenheit
FROM readings
WHERE temp IS NOT NULL;
