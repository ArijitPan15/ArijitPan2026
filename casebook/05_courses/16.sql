-- Task: Identify students whose score ever fell on a retake
-- Columns: ["student"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3]]

SELECT DISTINCT a.student
FROM attempts a
JOIN attempts b ON a.student = b.student
  AND a.topic = b.topic
  AND a.id < b.id
WHERE a.points > b.points;
