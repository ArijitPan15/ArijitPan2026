-- Task: Find all label pairs occurring on one issue or more, ordered alphabetically within each pair
-- Columns: ["first","second","occurrences"]
-- Order: any
-- Sample: [["bug","regression",2],["bug","urgent",2],["bug","ux",1],["regression","urgent",1]]
-- Extended: [["bug","help",1],["bug","regression",2],["bug","urgent",2],["bug","ux",1],["regression","urgent",2]]

SELECT a.label AS first, b.label AS second, count(*) AS occurrences
FROM tags a
JOIN tags b ON a.issue = b.issue
  AND a.label < b.label
GROUP BY a.label, b.label;
