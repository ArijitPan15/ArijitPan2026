-- Task: Count calls per occupied ten second window starting at zero
-- Columns: ["window_start","calls"]
-- Order: any
-- Sample: [[0,4],[10,2],[20,1],[30,2]]
-- Extended: [[0,4],[10,2],[20,1],[30,2],[40,2],[60,1]]

SELECT sec / 10 * 10 AS window_start, count(*) AS calls
FROM requests
GROUP BY window_start;
