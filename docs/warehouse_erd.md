
# Retail Sales Data Warehouse ERD

```mermaid
erDiagram
    DIM_CUSTOMER ||--o{ FACT_ORDER_ITEMS : places
    DIM_PRODUCT ||--o{ FACT_ORDER_ITEMS : contains
    DIM_DATE ||--o{ FACT_ORDER_ITEMS : records
    DIM_ADDRESS ||--o{ FACT_ORDER_ITEMS : ships_to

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
```

## Fact Table Grain

One row in `FACT_ORDER_ITEMS` represents one individual product line item within an order.

## Design Decisions

- I used star schema  to simplify analytical queries and surrogate keys were generated using MD5 hashes for the customer, product and address dimensions.
- The date dimension uses an integer date key in YYYYMMDD format.
- I stored the category information directly in the product dimension to avoid unnecessary snowflaking.
- I also kept address dimension separate to support analysis by customer shipping location.
