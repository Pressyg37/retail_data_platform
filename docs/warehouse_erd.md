
# Retail Sales Data Warehouse ERD

```mermaid
erDiagram
    DIM_CUSTOMER ||--o{ FACT_ORDER_ITEMS : relates_to
    DIM_PRODUCT ||--o{ FACT_ORDER_ITEMS : contains
    DIM_DATE ||--o{ FACT_ORDER_ITEMS : records
    DIM_ADDRESS ||--o{ FACT_ORDER_ITEMS : ships_to

    DIM_CUSTOMER ||--o{ FACT_PAYMENTS : makes
    DIM_DATE ||--o{ FACT_PAYMENTS : records

    DIM_CUSTOMER {
        varchar customer_key PK
        bigint customer_id
        string first_name
        string last_name
        string email
        string city
        string country
    }

    DIM_PRODUCT {
        varchar product_key PK
        bigint product_id
        string product_name
        string sku
        string category_name
        decimal unit_price
        decimal cost_price
    }

    DIM_DATE {
        int date_key PK
        date full_date
        int year
        int month
        int day
    }

    DIM_ADDRESS {
        varchar address_key PK
        bigint address_id
        bigint customer_id
        string address_type
        string address_line
        string city
        string state
        string country
        string postal_code
        boolean is_default
    }

    FACT_ORDER_ITEMS {
        bigint order_item_id PK
        bigint order_id
        varchar customer_key FK
        varchar product_key FK
        int date_key FK
        varchar address_key FK
        int quantity
        decimal unit_price
        decimal discount_pct
        decimal gross_amount
        decimal discount_amount
        decimal net_sales_amount
        timestamp updated_at
    }

    FACT_PAYMENTS {
        bigint payment_id PK
        bigint order_id
        varchar customer_key FK
        int payment_date_key FK
        string payment_method
        string payment_status
        decimal amount
        string transaction_ref
        timestamp paid_at
        timestamp created_at
        timestamp updated_at
    }
```

fact table grains
FACT_ORDER_ITEMS: One row represents one individual product line item within an order.

FACT_PAYMENTS: One row represents one individual payment transaction. An order may have multiple payment transactions.

design decisions

- The warehouse uses a fact constellation (galaxy) schema, with two fact tables sharing customer and date dimensions.
- FACT_PAYMENTS supports analysis of payment methods, transaction amounts and payment statuses.
- Payment dates use paid_at, falling back to created_at when paid_at is unavailable.
- Customer information for payments is obtained through the relationship between payments and orders.
- The two fact tables have different grains and should be analysed separately to avoid double-counting.