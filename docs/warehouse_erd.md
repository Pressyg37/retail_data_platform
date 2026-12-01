
erDiagram
    DIM_CUSTOMER ||--o{ FACT_ORDER_ITEMS : places
    DIM_PRODUCT ||--o{ FACT_ORDER_ITEMS : contains
    DIM_DATE ||--o{ FACT_ORDER_ITEMS : records
    DIM_ADDRESS ||--o{ FACT_ORDER_ITEMS : ships_to

    DIM_CUSTOMER {
        int customer_key PK
        bigint customer_id
        string first_name
        string last_name
        string email
    }

    DIM_PRODUCT {
        int product_key PK
        bigint product_id
        string product_name
        string sku
        decimal unit_price
        string category_name
    }

    DIM_DATE {
        int date_key PK
        date full_date
        int day
        int month
        string month_name
        int quarter
        int year
    }

    DIM_ADDRESS {
        int address_key PK
        bigint address_id
        string city
        string state
        string country
    }

    FACT_ORDER_ITEMS {
        bigint order_item_id PK
        bigint order_id
        int customer_key FK
        int product_key FK
        int date_key FK
        int address_key FK
        int quantity
        decimal unit_price
        decimal discount_pct
        decimal gross_amount
        decimal discount_amount
        decimal net_sales_amount
    }
