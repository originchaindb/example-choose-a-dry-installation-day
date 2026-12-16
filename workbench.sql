-- Choose a dry installation day
-- Run each statement separately in a fresh development database.

CREATE TABLE unishop.forecast (id TEXT PRIMARY KEY, day_no BIGINT, rain_mm BIGINT, crew BIGINT);

INSERT INTO unishop.forecast VALUES ('A', 1, 0, 0), ('B', 2, 5, 1), ('C', 3, 0, 1);

SELECT day_no, rain_mm
FROM unishop.forecast
ORDER BY day_no;

SELECT day_no
FROM unishop.forecast
WHERE rain_mm = 0
AND crew = 1
ORDER BY day_no LIMIT 1;
