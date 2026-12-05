
# Retail Sales Data Warehouse

## Project Overview

This project involves building a retail sales data warehouse to transform raw retail data into structured and reliable data for business analysis.

In the project i used Python for data ingestion, PostgreSQL for data storage, and dbt for data transformation, testing, and documentation.

The goal is to create a structured analytical environment that supports reporting and helps uncover useful insights from retail sales data.


## Project Architecture

This project follows an ETL (Extract, Transform, Load) workflow:

1. **Source:** Retail data is stored in a Supabase-hosted PostgreSQL database.
2. **Ingestion:** Python extracts data from the source database and loads it into the local PostgreSQL staging schema.
3. **Transformation:** dbt transforms the staged data into dimension and fact tables in the analytics schema.
4. **Analysis:** SQL queries are used to generate business insights from the warehouse.

### Architecture Flow

```mermaid
flowchart TD
    A[Supabase PostgreSQL] --> B[Python ETL Pipeline]
    B --> C[Local PostgreSQL - Staging]
    C --> D[dbt Transformation]
    D --> E[Analytics Schema]
    E --> F[SQL Analysis and Insights]
```

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data extraction and ingestion |
| Pandas | Data handling and processing |
| PostgreSQL | Source database and local data warehouse |
| Supabase | Hosted source database |
| dbt Core | Data transformation, testing and documentation |
| SQL | Data analysis and querying |
| Git and GitHub | Version control and project management |
| VS Code | Development environment |


# Project Structure

```text
retail-data-platform/
│
├── dbt_project/
│   ├── models/
│   │   ├── staging/
│   │   ├── marts/
│   │   └── seeds/
│   ├── dbt_project.yml
│   └── ...
│
├── docs/
│   ├── warehouse_erd.md
│   ├── warehouse_design.md
│   ├── data_quality.md
│   └── dbt_lineage.png
│
├── logs/
├── sql/
│   └── analysis_queries.sql
├── src/
├── tests/
├── requirements.txt
├── watermarks.json
└── README.md
```


# Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Pressyg37/retail_data_platform.git
cd retail_data_platform

python -m venv .venv
.venv\Scripts\activate

pip install -r requirements.txt

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and provide the required database connection details.


Do not share or commit your actual database credentials.

### 5. Configure dbt

Configure your PostgreSQL connection in the dbt `profiles.yml` file.


## Running the Project

### 1. Run the Python ETL Pipeline

```bash
python -m src.main
```

This command executes the data ingestion pipeline, extracting data from the source database and loading it into the local PostgreSQL staging schema.

### 2. Run dbt Transformations

```bash
dbt seed --project-dir dbt_project
dbt run --project-dir dbt_project
```

This loads the reference seed and builds the staging and analytical models.

### 3. Run Data Quality Tests

```bash
dbt test --project-dir dbt_project
```

This executes the configured data quality tests.

### 4. Generate dbt Documentation

```bash
dbt docs generate --project-dir dbt_project
dbt docs serve --project-dir dbt_project
```

This generates and serves the dbt documentation, including the model lineage graph.


## SQL Analysis

Five analytical queries were developed to generate business insights from the retail data warehouse:

1. **Monthly Revenue Analysis:** Compares monthly revenue with the previous month using `LAG()`.
2. **Top 5 Products by Category:** Identifies the five highest revenue-generating products within each category using window functions.
3. **Customer Lifetime Value:** Calculates customer lifetime value and segments customers into Gold, Silver and Bronze tiers.
4. **Payment Success Rate:** Evaluates successful payment transactions across different payment methods.
5. **New vs Returning Customers:** Tracks first-time and repeat customers across different months.

The queries are available in `sql/analysis_queries.sql`.


## Data Warehouse Design

The analytical warehouse follows a **star schema** consisting of one fact table and four dimension tables.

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

### Fact Table Design

The warehouse uses a fact constellation (galaxy) schema consisting of two fact tables:

- **FACT_ORDER_ITEMS:** One row represents an individual product line item within an order. It supports sales analysis by product, customer, date and shipping address.
- **FACT_PAYMENTS:** One row represents an individual payment transaction. It supports analysis of payment amounts, payment methods and payment statuses.

Both fact tables share the customer and date dimensions. Payment customer information is obtained through the relationship between payments and orders.



### Dimension Tables
- `dbt_dim_customer`: Contains customer information.
- `dbt_dim_product`: Contains product and category information.
- `dbt_dim_date`: Provides date-related attributes for time-based analysis.
- `dbt_dim_address`: Contains customer shipping address information.

### Fact Table Grain

FACT_ORDER_ITEMS: Each row in the fact table represents one product line item within an order.

FACT_PAYMENTS: One row represents one individual payment transaction. An order may have multiple payment transactions.

The warehouse supports analysis of sales performance, products, customers, dates and shipping locations.

## Data Quality and Testing

Data quality was maintained through standardization and validation processes.

- Text fields were standardized using SQL functions such as `TRIM()` and `LOWER()`.
- dbt tests were implemented to check for missing values, duplicates, valid relationships and accepted values.
- A payment reference seed was created to validate payment methods and statuses.

### Test Results

The initial full dbt test suite completed successfully:

- Tests passed: 33
- Errors: 0
- Warnings: 0

Following the addition of `dbt_fact_payments`, payment-specific tests were executed:

- Tests passed: 9
- Errors: 0
- Warnings: 0

Further details are available in `docs/data_quality.md`.


## Project Outcomes

Through this project, I developed a retail sales data warehouse that:

- Automates data ingestion from a PostgreSQL source database.
- Supports full and incremental data loading.
- Organizes retail data into a structured star schema.
- Uses dbt for data transformation, testing and documentation.
- Provides analytical queries for exploring sales performance, customer behavior, product performance and payment trends.

The project demonstrates the application of Python, SQL, PostgreSQL, dbt and Git in building a data engineering workflow.

## Author

Developed as a data engineering practical project.