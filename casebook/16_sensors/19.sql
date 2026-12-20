-- Task: Average valid temperatures in the current and two prior clock hours to two decimals by site
-- Columns: ["id","rolling"]
-- Order: any
-- Sample: [[2,15.0],[4,15.0],[6,25.0],[8,25.5],[10,24.0],[1,12.0],[3,13.0],[5,13.67],[7,11.5],[9,8.0]]
-- Extended: [[2,15.0],[4,15.0],[6,25.0],[8,25.5],[10,24.0],[12,22.67],[1,12.0],[3,13.0],[5,13.67],[7,11.5],[9,8.0],[11,3.0],[13,15.0],[14,15.5]]

SELECT id, round(avg(temp) OVER (PARTITION BY site ORDER BY hour RANGE BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS rolling
FROM readings;
