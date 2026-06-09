CREATE DATABASE ecommerce_db;
CREATE TABLE ecommerce_sales (
    product_id INT,
    product_name VARCHAR(255),
    category VARCHAR(100),
    price FLOAT,
    review_score FLOAT,
    review_count INT,
    sales_month_1 INT,
    sales_month_2 INT,
    sales_month_3 INT,
    sales_month_4 INT,
    sales_month_5 INT,
    sales_month_6 INT,
    sales_month_7 INT,
    sales_month_8 INT,
    sales_month_9 INT,
    sales_month_10 INT,
    sales_month_11 INT,
    sales_month_12 INT
);
SELECT * FROM ecommerce_sales
LIMIT 5;

SELECT product_name,
       (sales_month_1 + sales_month_2 + sales_month_3 +
        sales_month_4 + sales_month_5 + sales_month_6 +
        sales_month_7 + sales_month_8 + sales_month_9 +
        sales_month_10 + sales_month_11 + sales_month_12) AS total_sales
FROM ecommerce_sales
ORDER BY total_sales DESC
LIMIT 10;

SELECT category,
       SUM(
           sales_month_1 + sales_month_2 + sales_month_3 +
           sales_month_4 + sales_month_5 + sales_month_6 +
           sales_month_7 + sales_month_8 + sales_month_9 +
           sales_month_10 + sales_month_11 + sales_month_12
       ) AS total_category_sales
FROM ecommerce_sales
GROUP BY category
ORDER BY total_category_sales DESC;

SELECT AVG(review_score) AS average_review_score
FROM ecommerce_sales;

SELECT product_name, review_count
FROM ecommerce_sales
ORDER BY review_count DESC
LIMIT 10;