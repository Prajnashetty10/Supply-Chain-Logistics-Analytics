-- Avg delay per vendor
SELECT Vendor, AVG(DATEDIFF(Delivery_Date, Expected_Date)) 
FROM logistics_data
GROUP BY Vendor;

-- On-time delivery %
SELECT 
(SUM(CASE WHEN Delivery_Date <= Expected_Date THEN 1 ELSE 0 END) * 100.0 / COUNT(*))
FROM logistics_data;

-- High delay orders
SELECT * FROM logistics_data
WHERE DATEDIFF(Delivery_Date, Expected_Date) > 2;

-- Top vendor
SELECT Vendor
FROM logistics_data
GROUP BY Vendor
ORDER BY AVG(DATEDIFF(Delivery_Date, Expected_Date)) ASC
LIMIT 1;