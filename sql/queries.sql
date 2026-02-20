-- ============================================================
-- ONLINE SHOPPING CUSTOMER BEHAVIOR ANALYSIS
-- SQL Queries for Data Analysis
-- ============================================================

-- ============================================================
-- SECTION 1: BASIC EXPLORATORY QUERIES
-- ============================================================

-- 1.1 Overview Statistics
-- -------------------------------------------------------------
SELECT 
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    COUNT(DISTINCT Product_Name) AS Total_Products,
    COUNT(DISTINCT Product_Category) AS Total_Categories,
    SUM(Total_Amount) AS Total_Revenue,
    AVG(Total_Amount) AS Average_Order_Value,
    MIN(Order_Date) AS First_Order_Date,
    MAX(Order_Date) AS Last_Order_Date
FROM online_shopping;


-- 1.2 Data Quality Check
-- -------------------------------------------------------------
SELECT 
    'Customer ID' AS Field,
    COUNT(*) AS Total_Rows,
    COUNT(Customer_ID) AS Non_Null,
    COUNT(*) - COUNT(Customer_ID) AS Null_Count,
    ROUND((COUNT(*) - COUNT(Customer_ID)) * 100.0 / COUNT(*), 2) AS Null_Percentage
FROM online_shopping
UNION ALL
SELECT 
    'Order ID',
    COUNT(*),
    COUNT(Order_ID),
    COUNT(*) - COUNT(Order_ID),
    ROUND((COUNT(*) - COUNT(Order_ID)) * 100.0 / COUNT(*), 2)
FROM online_shopping
UNION ALL
SELECT 
    'Total Amount',
    COUNT(*),
    COUNT(Total_Amount),
    COUNT(*) - COUNT(Total_Amount),
    ROUND((COUNT(*) - COUNT(Total_Amount)) * 100.0 / COUNT(*), 2)
FROM online_shopping;


-- ============================================================
-- SECTION 2: PURCHASE BEHAVIOR ANALYSIS
-- ============================================================

-- 2.1 Purchase Frequency by Customer
-- -------------------------------------------------------------
SELECT 
    Customer_ID,
    COUNT(Order_ID) AS Total_Orders,
    COUNT(DISTINCT DATE(Order_Date)) AS Unique_Shopping_Days,
    SUM(Total_Amount) AS Total_Spent,
    AVG(Total_Amount) AS Average_Order_Value
FROM online_shopping
GROUP BY Customer_ID
ORDER BY Total_Orders DESC
LIMIT 20;


-- 2.2 Most Popular Product Categories
-- -------------------------------------------------------------
SELECT 
    Product_Category,
    COUNT(Order_ID) AS Order_Count,
    SUM(Quantity) AS Total_Quantity_Sold,
    SUM(Total_Amount) AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers
FROM online_shopping
GROUP BY Product_Category
ORDER BY Total_Revenue DESC;


-- 2.3 Average Order Value Analysis
-- -------------------------------------------------------------
-- Overall AOV
SELECT 
    'Overall' AS Category,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value,
    ROUND(MIN(Total_Amount), 2) AS Min_Order_Value,
    ROUND(MAX(Total_Amount), 2) AS Max_Order_Value,
    ROUND(STDDEV(Total_Amount), 2) AS Std_Deviation
FROM online_shopping

UNION ALL

-- AOV by Category
SELECT 
    Product_Category,
    ROUND(AVG(Total_Amount), 2),
    ROUND(MIN(Total_Amount), 2),
    ROUND(MAX(Total_Amount), 2),
    ROUND(STDDEV(Total_Amount), 2)
FROM online_shopping
GROUP BY Product_Category
ORDER BY Avg_Order_Value DESC;


-- 2.4 Payment Method Distribution
-- -------------------------------------------------------------
SELECT 
    Payment_Method,
    COUNT(*) AS Transaction_Count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS Percentage,
    SUM(Total_Amount) AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers
FROM online_shopping
GROUP BY Payment_Method
ORDER BY Transaction_Count DESC;


-- 2.5 Top 10 Best-Selling Products
-- -------------------------------------------------------------
SELECT 
    Product_Name,
    Product_Category,
    SUM(Quantity) AS Total_Quantity,
    SUM(Total_Amount) AS Total_Revenue,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers,
    COUNT(Order_ID) AS Order_Count
FROM online_shopping
GROUP BY Product_Name, Product_Category
ORDER BY Total_Quantity DESC
LIMIT 10;


-- 2.6 Top 10 Products by Revenue
-- -------------------------------------------------------------
SELECT 
    Product_Name,
    Product_Category,
    SUM(Total_Amount) AS Total_Revenue,
    SUM(Quantity) AS Total_Quantity,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers,
    ROUND(AVG(Total_Amount), 2) AS Avg_Price
FROM online_shopping
GROUP BY Product_Name, Product_Category
ORDER BY Total_Revenue DESC
LIMIT 10;


-- ============================================================
-- SECTION 3: GEOGRAPHIC ANALYSIS
-- ============================================================

-- 3.1 Customer Distribution by City
-- -------------------------------------------------------------
SELECT 
    City,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    COUNT(Order_ID) AS Total_Orders,
    SUM(Total_Amount) AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value,
    ROUND(SUM(Total_Amount) / COUNT(DISTINCT Customer_ID), 2) AS Revenue_Per_Customer
FROM online_shopping
GROUP BY City
ORDER BY Total_Revenue DESC
LIMIT 15;


-- 3.2 City-wise Category Preference
-- -------------------------------------------------------------
SELECT 
    City,
    Product_Category,
    COUNT(Order_ID) AS Order_Count,
    SUM(Total_Amount) AS Total_Revenue
FROM online_shopping
GROUP BY City, Product_Category
ORDER BY City, Total_Revenue DESC;


-- ============================================================
-- SECTION 4: TEMPORAL ANALYSIS
-- ============================================================

-- 4.1 Monthly Sales Trend
-- -------------------------------------------------------------
SELECT 
    YEAR(Order_Date) AS Year,
    MONTH(Order_Date) AS Month,
    COUNT(Order_ID) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers,
    SUM(Total_Amount) AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value
FROM online_shopping
GROUP BY YEAR(Order_Date), MONTH(Order_Date)
ORDER BY Year, Month;


-- 4.2 Quarterly Performance
-- -------------------------------------------------------------
SELECT 
    YEAR(Order_Date) AS Year,
    QUARTER(Order_Date) AS Quarter,
    COUNT(Order_ID) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers,
    SUM(Total_Amount) AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value
FROM online_shopping
GROUP BY YEAR(Order_Date), QUARTER(Order_Date)
ORDER BY Year, Quarter;


-- 4.3 Seasonal Sales Analysis
-- -------------------------------------------------------------
SELECT 
    CASE 
        WHEN MONTH(Order_Date) IN (12, 1, 2) THEN 'Winter'
        WHEN MONTH(Order_Date) IN (3, 4, 5) THEN 'Spring'
        WHEN MONTH(Order_Date) IN (6, 7, 8) THEN 'Summer'
        ELSE 'Fall'
    END AS Season,
    COUNT(Order_ID) AS Total_Orders,
    SUM(Total_Amount) AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers
FROM online_shopping
GROUP BY Season
ORDER BY 
    CASE Season
        WHEN 'Winter' THEN 1
        WHEN 'Spring' THEN 2
        WHEN 'Summer' THEN 3
        WHEN 'Fall' THEN 4
    END;


-- 4.4 Day of Week Analysis
-- -------------------------------------------------------------
SELECT 
    DAYNAME(Order_Date) AS Day_of_Week,
    COUNT(Order_ID) AS Total_Orders,
    SUM(Total_Amount) AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers
FROM online_shopping
GROUP BY DAYNAME(Order_Date), DAYOFWEEK(Order_Date)
ORDER BY DAYOFWEEK(Order_Date);


-- 4.5 Hour of Day Analysis (if timestamp available)
-- -------------------------------------------------------------
SELECT 
    HOUR(Order_Date) AS Hour_of_Day,
    COUNT(Order_ID) AS Total_Orders,
    SUM(Total_Amount) AS Total_Revenue
FROM online_shopping
WHERE Order_Date IS NOT NULL
GROUP BY HOUR(Order_Date)
ORDER BY Hour_of_Day;


-- ============================================================
-- SECTION 5: CUSTOMER ANALYSIS
-- ============================================================

-- 5.1 Customer Lifetime Value (CLV)
-- -------------------------------------------------------------
SELECT 
    Customer_ID,
    COUNT(Order_ID) AS Total_Orders,
    SUM(Total_Amount) AS Total_Spend,
    AVG(Total_Amount) AS Avg_Order_Value,
    MIN(Order_Date) AS First_Order,
    MAX(Order_Date) AS Last_Order,
    DATEDIFF(MAX(Order_Date), MIN(Order_Date)) + 1 AS Customer_Lifespan_Days,
    ROUND(SUM(Total_Amount) / (DATEDIFF(MAX(Order_Date), MIN(Order_Date)) + 1) * 30, 2) AS Monthly_Value
FROM online_shopping
GROUP BY Customer_ID
ORDER BY Total_Spend DESC
LIMIT 20;


-- 5.2 New vs Returning Customers
-- -------------------------------------------------------------
WITH customer_first_order AS (
    SELECT 
        Customer_ID,
        MIN(Order_Date) AS First_Order_Date
    FROM online_shopping
    GROUP BY Customer_ID
)
SELECT 
    DATE_FORMAT(o.Order_Date, '%Y-%m') AS Month,
    COUNT(DISTINCT CASE WHEN o.Order_Date = c.First_Order_Date THEN o.Customer_ID END) AS New_Customers,
    COUNT(DISTINCT CASE WHEN o.Order_Date > c.First_Order_Date THEN o.Customer_ID END) AS Returning_Customers
FROM online_shopping o
JOIN customer_first_order c ON o.Customer_ID = c.Customer_ID
GROUP BY DATE_FORMAT(o.Order_Date, '%Y-%m')
ORDER BY Month;


-- 5.3 Customer Cohort Analysis
-- -------------------------------------------------------------
WITH customer_cohort AS (
    SELECT 
        Customer_ID,
        DATE_FORMAT(MIN(Order_Date), '%Y-%m') AS Cohort_Month
    FROM online_shopping
    GROUP BY Customer_ID
),
cohort_data AS (
    SELECT 
        c.Cohort_Month,
        DATE_FORMAT(o.Order_Date, '%Y-%m') AS Order_Month,
        PERIOD_DIFF(DATE_FORMAT(o.Order_Date, '%Y%m'), DATE_FORMAT(c.Cohort_Month, '%Y%m')) AS Months_Since_First_Order,
        COUNT(DISTINCT o.Customer_ID) AS Customers
    FROM online_shopping o
    JOIN customer_cohort c ON o.Customer_ID = c.Customer_ID
    GROUP BY c.Cohort_Month, DATE_FORMAT(o.Order_Date, '%Y-%m')
)
SELECT 
    Cohort_Month,
    MAX(CASE WHEN Months_Since_First_Order = 0 THEN Customers END) AS Month_0,
    MAX(CASE WHEN Months_Since_First_Order = 1 THEN Customers END) AS Month_1,
    MAX(CASE WHEN Months_Since_First_Order = 2 THEN Customers END) AS Month_2,
    MAX(CASE WHEN Months_Since_First_Order = 3 THEN Customers END) AS Month_3
FROM cohort_data
GROUP BY Cohort_Month
ORDER BY Cohort_Month;


-- ============================================================
-- SECTION 6: RFM ANALYSIS (Recency, Frequency, Monetary)
-- ============================================================

-- 6.1 Calculate RFM Metrics
-- -------------------------------------------------------------
WITH rfm_raw AS (
    SELECT 
        Customer_ID,
        DATEDIFF(CURRENT_DATE, MAX(Order_Date)) AS Recency,
        COUNT(Order_ID) AS Frequency,
        SUM(Total_Amount) AS Monetary
    FROM online_shopping
    GROUP BY Customer_ID
),
rfm_scores AS (
    SELECT 
        Customer_ID,
        Recency,
        Frequency,
        Monetary,
        NTILE(5) OVER (ORDER BY Recency DESC) AS R_Score,
        NTILE(5) OVER (ORDER BY Frequency ASC) AS F_Score,
        NTILE(5) OVER (ORDER BY Monetary ASC) AS M_Score
    FROM rfm_raw
)
SELECT 
    Customer_ID,
    Recency,
    Frequency,
    Monetary,
    R_Score,
    F_Score,
    M_Score,
    CONCAT(R_Score, F_Score, M_Score) AS RFM_Score,
    (R_Score + F_Score + M_Score) AS RFM_Total
FROM rfm_scores
ORDER BY RFM_Total DESC;


-- 6.2 Customer Segmentation
-- -------------------------------------------------------------
WITH rfm_calc AS (
    SELECT 
        Customer_ID,
        DATEDIFF(CURRENT_DATE, MAX(Order_Date)) AS Recency,
        COUNT(Order_ID) AS Frequency,
        SUM(Total_Amount) AS Monetary
    FROM online_shopping
    GROUP BY Customer_ID
),
rfm_scores AS (
    SELECT 
        Customer_ID,
        Recency,
        Frequency,
        Monetary,
        NTILE(5) OVER (ORDER BY Recency DESC) AS R_Score,
        NTILE(5) OVER (ORDER BY Frequency ASC) AS F_Score,
        NTILE(5) OVER (ORDER BY Monetary ASC) AS M_Score
    FROM rfm_calc
),
rfm_with_segment AS (
    SELECT 
        *,
        CONCAT(R_Score, F_Score, M_Score) AS RFM_Score,
        CASE 
            WHEN R_Score >= 4 AND F_Score >= 4 AND M_Score >= 4 THEN 'Champions'
            WHEN R_Score >= 3 AND F_Score >= 3 AND M_Score >= 3 THEN 'Loyal Customers'
            WHEN R_Score >= 4 AND F_Score <= 2 THEN 'New Customers'
            WHEN R_Score <= 2 AND F_Score >= 4 THEN 'At Risk'
            WHEN R_Score <= 2 AND F_Score <= 2 THEN 'Lost'
            WHEN R_Score >= 3 AND F_Score >= 4 THEN 'Potential Loyalists'
            WHEN R_Score >= 4 AND F_Score BETWEEN 2 AND 3 THEN 'Promising'
            WHEN R_Score BETWEEN 2 AND 3 AND F_Score BETWEEN 2 AND 3 THEN 'Need Attention'
            WHEN R_Score <= 2 AND F_Score >= 3 THEN 'Can\'t Lose Them'
            ELSE 'Hibernating'
        END AS Segment
    FROM rfm_scores
)
SELECT 
    Segment,
    COUNT(*) AS Customer_Count,
    ROUND(AVG(Recency), 2) AS Avg_Recency,
    ROUND(AVG(Frequency), 2) AS Avg_Frequency,
    ROUND(AVG(Monetary), 2) AS Avg_Monetary,
    SUM(Monetary) AS Total_Revenue,
    ROUND(AVG(Recency), 0) || ' days' AS Avg_Days_Since_Purchase
FROM rfm_with_segment
GROUP BY Segment
ORDER BY Customer_Count DESC;


-- ============================================================
-- SECTION 7: PRODUCT PERFORMANCE
-- ============================================================

-- 7.1 Product Performance Matrix
-- -------------------------------------------------------------
SELECT 
    Product_Name,
    Product_Category,
    SUM(Quantity) AS Total_Quantity_Sold,
    SUM(Total_Amount) AS Total_Revenue,
    COUNT(DISTINCT Customer_ID) AS Unique_Buyers,
    ROUND(AVG(Total_Amount), 2) AS Avg_Price,
    ROUND(SUM(Total_Amount) / SUM(Quantity), 2) AS Unit_Price
FROM online_shopping
GROUP BY Product_Name, Product_Category
ORDER BY Total_Revenue DESC;


-- 7.2 Category Performance by Month
-- -------------------------------------------------------------
SELECT 
    Product_Category,
    DATE_FORMAT(Order_Date, '%Y-%m') AS Month,
    COUNT(Order_ID) AS Order_Count,
    SUM(Total_Amount) AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value
FROM online_shopping
GROUP BY Product_Category, DATE_FORMAT(Order_Date, '%Y-%m')
ORDER BY Product_Category, Month;


-- ============================================================
-- SECTION 8: ADVANCED ANALYTICS
-- ============================================================

-- 8.1 Month-over-Month Growth
-- -------------------------------------------------------------
WITH monthly_revenue AS (
    SELECT 
        DATE_FORMAT(Order_Date, '%Y-%m') AS Month,
        SUM(Total_Amount) AS Revenue
    FROM online_shopping
    GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
)
SELECT 
    Month,
    Revenue,
    LAG(Revenue) OVER (ORDER BY Month) AS Previous_Month_Revenue,
    ROUND(
        (Revenue - LAG(Revenue) OVER (ORDER BY Month)) / 
        LAG(Revenue) OVER (ORDER BY Month) * 100, 2
    ) AS Growth_Rate_Percent
FROM monthly_revenue
ORDER BY Month;


-- 8.2 Running Total Revenue
-- -------------------------------------------------------------
SELECT 
    DATE(Order_Date) AS Order_Date,
    SUM(Total_Amount) AS Daily_Revenue,
    SUM(SUM(Total_Amount)) OVER (ORDER BY DATE(Order_Date)) AS Running_Total
FROM online_shopping
GROUP BY DATE(Order_Date)
ORDER BY Order_Date;


-- 8.3 Top Customers by Year
-- -------------------------------------------------------------
WITH yearly_customer_rank AS (
    SELECT 
        YEAR(Order_Date) AS Year,
        Customer_ID,
        SUM(Total_Amount) AS Total_Spend,
        RANK() OVER (PARTITION BY YEAR(Order_Date) ORDER BY SUM(Total_Amount) DESC) AS Rank
    FROM online_shopping
    GROUP BY YEAR(Order_Date), Customer_ID
)
SELECT * FROM yearly_customer_rank
WHERE Rank <= 10
ORDER BY Year, Rank;


-- ============================================================
-- SECTION 9: BUSINESS INSIGHTS QUERIES
-- ============================================================

-- 9.1 High-Value Customer Identification
-- -------------------------------------------------------------
SELECT 
    Customer_ID,
    COUNT(Order_ID) AS Total_Orders,
    SUM(Total_Amount) AS Total_Spend,
    AVG(Total_Amount) AS Avg_Order_Value,
    MAX(Order_Date) AS Last_Order_Date,
    DATEDIFF(CURRENT_DATE, MAX(Order_Date)) AS Days_Since_Last_Order
FROM online_shopping
GROUP BY Customer_ID
HAVING SUM(Total_Amount) >= (
    SELECT PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY SUM(Total_Amount))
    FROM online_shopping
    GROUP BY Customer_ID
)
ORDER BY Total_Spend DESC;


-- 9.2 At-Risk Customers (Haven't purchased in 90+ days)
-- -------------------------------------------------------------
SELECT 
    Customer_ID,
    COUNT(Order_ID) AS Total_Orders,
    SUM(Total_Amount) AS Total_Spend,
    MAX(Order_Date) AS Last_Order_Date,
    DATEDIFF(CURRENT_DATE, MAX(Order_Date)) AS Days_Since_Last_Order
FROM online_shopping
GROUP BY Customer_ID
HAVING DATEDIFF(CURRENT_DATE, MAX(Order_Date)) >= 90
ORDER BY Total_Spend DESC;


-- 9.3 Products Frequently Bought Together
-- -------------------------------------------------------------
SELECT 
    a.Product_Name AS Product_1,
    b.Product_Name AS Product_2,
    COUNT(*) AS Times_Bought_Together
FROM online_shopping a
JOIN online_shopping b 
    ON a.Order_ID = b.Order_ID 
    AND a.Product_Name < b.Product_Name
GROUP BY a.Product_Name, b.Product_Name
HAVING COUNT(*) >= 5
ORDER BY Times_Bought_Together DESC
LIMIT 20;


-- ============================================================
-- END OF SQL QUERIES
-- ============================================================
