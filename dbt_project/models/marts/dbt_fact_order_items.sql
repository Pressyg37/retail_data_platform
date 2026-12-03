{{ config(
    materialized='incremental',
    unique_key='order_item_id',
    incremental_strategy='delete+insert'
) }}

SELECT
    oi.order_item_id,
    oi.order_id,

    MD5(o.customer_id::text) AS customer_key,
    MD5(oi.product_id::text) AS product_key,
    TO_CHAR(o.order_date::DATE, 'YYYYMMDD')::INTEGER AS date_key,
    MD5(o.shipping_address_id::text) AS address_key,

    oi.quantity,
    oi.unit_price,
    COALESCE(oi.discount_pct, 0) AS discount_pct,

    oi.quantity * oi.unit_price AS gross_amount,

    oi.quantity * oi.unit_price
        * COALESCE(oi.discount_pct, 0) / 100.0
        AS discount_amount,

    oi.quantity * oi.unit_price
        * (1 - COALESCE(oi.discount_pct, 0) / 100.0)
        AS net_sales_amount,

    oi.updated_at

FROM {{ ref('stg_order_items') }} oi

JOIN {{ ref('stg_orders') }} o
    ON oi.order_id = o.order_id

{% if is_incremental() %}
WHERE oi.updated_at > (
    SELECT COALESCE(MAX(updated_at), '1900-01-01'::timestamp)
    FROM {{ this }}
)
{% endif %}