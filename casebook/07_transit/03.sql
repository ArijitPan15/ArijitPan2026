-- Task: Format each departure in 24-hour HH:MM time
-- Columns: ["id","departure"]
-- Order: any
-- Sample: [[1,"07:00"],[2,"07:05"],[3,"07:30"],[4,"07:50"],[5,"08:20"],[6,"09:00"],[7,"10:50"],[8,"11:50"]]
-- Extended: [[1,"07:00"],[2,"07:05"],[3,"07:30"],[4,"07:50"],[5,"08:20"],[6,"09:00"],[7,"10:50"],[8,"11:50"],[9,"12:00"],[10,"12:01"],[11,"12:30"]]

SELECT id, printf('%02d:%02d', start / 60, start % 60) AS departure
FROM trips;
