-- Task: Find the hour and station for missing temperatures
-- Columns: ["hour","site"]
-- Order: any
-- Sample: [[1,"Bay"],[5,"Hill"]]
-- Extended: [[1,"Bay"],[5,"Hill"]]

SELECT hour, site
FROM readings
WHERE temp IS NULL;
