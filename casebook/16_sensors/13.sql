-- Task: Show temperatures with missing values filled by site mean to one decimal
-- Columns: ["id","filled"]
-- Order: any
-- Sample: [[2,15],[4,21.8],[6,25],[8,26],[10,21],[1,12],[3,14],[5,15],[7,8],[9,12.3]]
-- Extended: [[2,15],[4,21.6],[6,25],[8,26],[10,21],[12,21],[1,12],[3,14],[5,15],[7,8],[9,9.4],[11,-2],[13,15],[14,16]]

SELECT id, coalesce(temp, round(avg(temp) OVER (PARTITION BY site), 1)) AS filled
FROM readings;
