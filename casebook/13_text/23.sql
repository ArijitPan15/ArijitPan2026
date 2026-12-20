-- Task: Count contacts who joined on a Saturday or Sunday
-- Columns: ["weekend"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3]]

SELECT count(*) AS weekend
FROM contacts
WHERE strftime('%w', joined) IN ('0', '6');
