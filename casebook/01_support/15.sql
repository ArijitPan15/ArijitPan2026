-- Task: Find the first ticket of each assigned agent
-- Columns: ["owner","first_arrival"]
-- Order: any
-- Sample: [[1,0],[2,15],[3,10]]
-- Extended: [[1,0],[2,15],[3,10],[4,62],[5,50]]

SELECT owner, min(opened) AS first_arrival
FROM tickets
WHERE owner IS NOT NULL
GROUP BY owner;
