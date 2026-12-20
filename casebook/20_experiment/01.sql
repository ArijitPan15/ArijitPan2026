-- Task: Report sample size per experiment variant
-- Columns: ["variant","assigned"]
-- Order: any
-- Sample: [["A",4],["B",4]]
-- Extended: [["A",5],["B",5]]

SELECT variant, count(*) AS assigned
FROM members
GROUP BY variant;
