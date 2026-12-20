-- Task: Calculate percentage of issues without labels to two decimals
-- Columns: ["untagged_pct"]
-- Order: any
-- Sample: [[12.5]]
-- Extended: [[9.09]]

SELECT round(100.0 * avg(id NOT IN (
    SELECT issue
    FROM tags
)), 2) AS untagged_pct
FROM issues;
