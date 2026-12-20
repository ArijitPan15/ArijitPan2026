-- Task: Show lowest nightly price by bed count
-- Columns: ["beds","cheapest"]
-- Order: any
-- Sample: [[1,600],[2,900],[4,1600]]
-- Extended: [[1,600],[2,900],[3,1450],[4,1600]]

SELECT beds, min(rate) AS cheapest
FROM rooms
GROUP BY beds;
