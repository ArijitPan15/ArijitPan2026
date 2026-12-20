-- Task: Compute average time from submission to success for successful attempts by worker to one decimal
-- Columns: ["worker","seconds"]
-- Order: any
-- Sample: [["W1",4.0],["W2",10.5]]
-- Extended: [["W1",4.0],["W2",10.5],["W3",3.0]]

SELECT worker, round(avg(ended - queued), 1) AS seconds
FROM jobs
WHERE state = 'done'
GROUP BY worker;
