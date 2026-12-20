-- Task: Count observed faults by type
-- Columns: ["code","occurrences"]
-- Order: any
-- Sample: [["dent",4],["scratch",2],["stain",3]]
-- Extended: [["crack",2],["dent",5],["scratch",2],["stain",4]]

SELECT code, count(*) AS occurrences
FROM faults
GROUP BY code;
