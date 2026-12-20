-- Task: Report the age of the oldest open issue per component on day 30
-- Columns: ["component","oldest"]
-- Order: any
-- Sample: [["api",26],["db",20],["ui",28]]
-- Extended: [["api",26],["db",20],["ui",28]]

SELECT component, 30 - min(opened) AS oldest
FROM issues
WHERE closed IS NULL
GROUP BY component;
