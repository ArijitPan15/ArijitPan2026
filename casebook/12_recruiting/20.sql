-- Task: Count the number of unique applications reaching each recorded stage
-- Columns: ["stage","reached"]
-- Order: any
-- Sample: [["accept",1],["interview",3],["offer",1],["reject",2],["screen",3]]
-- Extended: [["accept",2],["interview",4],["offer",3],["reject",3],["screen",4]]

SELECT stage, count(DISTINCT app) AS reached
FROM events
GROUP BY stage;
