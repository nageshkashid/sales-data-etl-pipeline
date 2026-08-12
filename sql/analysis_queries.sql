-- Select all records
SELECT *
FROM sales;


-- Check total number of records
SELECT COUNT(*) AS total_records
FROM sales;


-- Total revenue
SELECT SUM(Total_Revenue) AS total_revenue
FROM sales;


-- Total profit
SELECT SUM(Total_Profit) AS total_profit
FROM sales;


-- Revenue by region
SELECT
    Region,
    SUM(Total_Revenue) AS revenue
FROM sales
GROUP BY Region
ORDER BY revenue DESC;


-- Profit by region
SELECT
    Region,
    SUM(Total_Profit) AS profit
FROM sales
GROUP BY Region
ORDER BY profit DESC;


-- Sales by item type
SELECT
    Item_Type,
    SUM(Units_Sold) AS total_units_sold,
    SUM(Total_Revenue) AS revenue
FROM sales
GROUP BY Item_Type
ORDER BY revenue DESC;


-- Sales by sales channel
SELECT
    Sales_Channel,
    COUNT(*) AS orders,
    SUM(Total_Revenue) AS revenue,
    SUM(Total_Profit) AS profit
FROM sales
GROUP BY Sales_Channel;


-- Average shipping time
SELECT
    AVG(Shipping_Days) AS average_shipping_days
FROM sales;


-- Highest profit orders
SELECT
    Order_ID,
    Country,
    Item_Type,
    Total_Revenue,
    Total_Profit,
    Shipping_Days
FROM sales
ORDER BY Total_Profit DESC
LIMIT 10;