# Data Warehouse Design

## 1. Fact Table: fact_order_items

### Grain
One row represents one individual product item within a customer order.

### Measures
- Quantity
- Unit price
- Discount percentage
- Gross amount
- Discount amount
- Net sales amount

### Dimensions
- dim_customer
- dim_product
- dim_date
- dim_address

## 2. Fact Table: fact_payments

### Grain
One row represents one individual payment transaction associated with a customer order.

### Measures
- Payment amount

### Dimensions
- dim_customer
- dim_date

### Descriptive Attributes
- Payment method
- Payment status
- Transaction reference

### Date Handling
The payment date key is derived from `paid_at`. Where `paid_at` is unavailable, `created_at` is used as the fallback date.

## 3. Overall Warehouse Schema

The data warehouse uses a **fact constellation (galaxy) schema** consisting of two fact tables that share common dimensions.

- `fact_order_items` supports product sales and order-item analysis.
- `fact_payments` supports payment transaction and payment-status analysis.
- `dim_customer` and `dim_date` are shared by both fact tables.
- `dim_product` and `dim_address` are connected to `fact_order_items`.
