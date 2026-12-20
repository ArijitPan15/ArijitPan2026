-- Task: Compute the percentage of play starts skipped before 30 seconds to one decimal
-- Columns: ["early_skips"]
-- Order: any
-- Sample: [[20.0]]
-- Extended: [[21.4]]

SELECT round(100.0 * avg(seconds < 30), 1) AS early_skips
FROM plays;
