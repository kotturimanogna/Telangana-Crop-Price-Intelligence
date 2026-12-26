
SELECT COUNT(*) AS Total_Records
FROM dbo.mandi_prices;


SELECT
    Commodity,
    COUNT(*) AS Total_Records
FROM dbo.mandi_prices
GROUP BY Commodity;

SELECT
    Commodity,
    AVG(Modal_x0020_Price) AS Average_Price
FROM dbo.mandi_prices
GROUP BY Commodity;

SELECT
    Commodity,
    MAX(Modal_x0020_Price) AS Highest_Price
FROM dbo.mandi_prices
GROUP BY Commodity;