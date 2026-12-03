
-- 1. Comparing this monthly revenue vs previous month

WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', o.order_date)::DATE AS sales_month,
        SUM(
            oi.quantity * oi.unit_price
            * (1 - COALESCE(oi.discount_pct, 0) / 100.0)
        ) AS monthly_revenue
    FROM analytics.stg_orders o
    JOIN analytics.stg_order_items oi
        ON o.order_id = oi.order_id
    WHERE o.status IN ('complete', 'completed')
    GROUP BY 1
),

revenue_comparison AS (
    SELECT
        sales_month,
        monthly_revenue,
        LAG(monthly_revenue) OVER (
            ORDER BY sales_month
        ) AS previous_month_revenue
    FROM monthly_revenue
)

SELECT
    sales_month,
    ROUND(monthly_revenue, 2) AS monthly_revenue,
    ROUND(previous_month_revenue, 2) AS previous_month_revenue,
    ROUND(monthly_revenue - previous_month_revenue, 2)
        AS revenue_difference,
    ROUND(
        (monthly_revenue - previous_month_revenue)
        * 100.0 / NULLIF(previous_month_revenue, 0),
        2
    ) AS percentage_change
FROM revenue_comparison
ORDER BY sales_month;

-- Query 1 Shows monthly revenue trends and how sales change compared with the previous month.

-- 2. Checking Top 5 Products by Revenue Within Each Category

WITH product_revenue AS (
    SELECT
        c.category_name,
        p.product_name,
        SUM(
            oi.quantity * oi.unit_price
            * (1 - COALESCE(oi.discount_pct, 0) / 100.0)
        ) AS total_revenue
    FROM analytics.stg_order_items oi
    JOIN analytics.stg_products p
        ON oi.product_id = p.product_id
    JOIN analytics.stg_categories c
        ON p.category_id = c.category_id
    JOIN analytics.stg_orders o
        ON oi.order_id = o.order_id
    WHERE o.status IN ('complete', 'completed')
    GROUP BY
        c.category_name,
        p.product_id,
        p.product_name
),

ranked_products AS (
    SELECT
        category_name,
        product_name,
        total_revenue,
        ROW_NUMBER() OVER (
            PARTITION BY category_name
            ORDER BY total_revenue DESC
        ) AS product_rank
    FROM product_revenue
)

SELECT
    category_name,
    product_name,
    ROUND(total_revenue, 2) AS total_revenue,
    product_rank
FROM ranked_products
WHERE product_rank <= 5
ORDER BY category_name, product_rank;

-- Query 2 Identifies the five highest-revenue products in each product category.

-- 3. Checking Customer Lifetime Value and Customer Tiers

WITH customer_value AS (
    SELECT
        o.customer_id,
        c.first_name,
        c.last_name,
        SUM(
            oi.quantity * oi.unit_price
            * (1 - COALESCE(oi.discount_pct, 0) / 100.0)
        ) AS lifetime_value
    FROM analytics.stg_orders o
    JOIN analytics.stg_order_items oi
        ON o.order_id = oi.order_id
    JOIN analytics.stg_customers c
        ON o.customer_id = c.customer_id
    WHERE o.status IN ('complete', 'completed')
    GROUP BY
        o.customer_id,
        c.first_name,
        c.last_name
),

customer_ranking AS (
    SELECT
        *,
        NTILE(3) OVER (
            ORDER BY lifetime_value DESC
        ) AS customer_tier
    FROM customer_value
)

SELECT
    customer_id,
    first_name,
    last_name,
    ROUND(lifetime_value, 2) AS lifetime_value,
    CASE customer_tier
        WHEN 1 THEN 'Gold'
        WHEN 2 THEN 'Silver'
        WHEN 3 THEN 'Bronze'
    END AS customer_category
FROM customer_ranking
ORDER BY lifetime_value DESC;

-- Query 3 Ranks customers by lifetime spending and groups them into Gold, Silver and Bronze tiers.

-- 4. Checking Payment Success Rate by Payment Method

SELECT
    payment_method,
    COUNT(*) AS total_transactions,

    COUNT(*) FILTER (
        WHERE payment_status = 'successful'
    ) AS successful_transactions,

    ROUND(
        COUNT(*) FILTER (
            WHERE payment_status = 'successful'
        ) * 100.0 / NULLIF(COUNT(*), 0),
        2
    ) AS success_rate_percentage

FROM analytics.stg_payments
GROUP BY payment_method
ORDER BY success_rate_percentage DESC;

-- Query 4 Shows the proportion of payment transactions that were successful for each payment method.

-- 5. Checking New vs Returning Customers Each Month

WITH customer_orders AS (
    SELECT DISTINCT
        o.customer_id,
        DATE_TRUNC('month', o.order_date)::DATE AS order_month
    FROM analytics.stg_orders o
    WHERE o.status IN ('complete', 'completed')
),

first_purchase AS (
    SELECT
        customer_id,
        MIN(order_month) AS first_purchase_month
    FROM customer_orders
    GROUP BY customer_id
)

SELECT
    co.order_month,

    COUNT(DISTINCT CASE
        WHEN co.order_month = fp.first_purchase_month
        THEN co.customer_id
    END) AS new_customers,

    COUNT(DISTINCT CASE
        WHEN co.order_month > fp.first_purchase_month
        THEN co.customer_id
    END) AS returning_customers

FROM customer_orders co
JOIN first_purchase fp
    ON co.customer_id = fp.customer_id
GROUP BY co.order_month
ORDER BY co.order_month;

-- Query 5 Tracks how many customers are making their first purchase versus returning purchases each month.