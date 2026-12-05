
{{ config(materialized='table') }}

WITH payments AS (
    SELECT
        p.payment_id,
        p.order_id,
        o.customer_id,
        p.payment_method,
        p.payment_status,
        p.amount,
        p.transaction_ref,
        p.paid_at,
        p.created_at,
        p.updated_at,
        COALESCE(p.paid_at, p.created_at) AS payment_event_timestamp

    FROM {{ ref('stg_payments') }} as p

    LEFT JOIN {{ ref('stg_orders') }} as o
        ON p.order_id = o.order_id
)

SELECT
    p.payment_id,
    p.order_id,
    MD5(p.customer_id::text) AS customer_key,
    TO_CHAR(
        p.payment_event_timestamp::DATE,
        'YYYYMMDD'
    )::INTEGER AS payment_date_key,
    p.payment_method,
    p.payment_status,
    p.amount,
    p.transaction_ref,
    p.paid_at,
    p.created_at,
    p.updated_at

FROM payments as p
