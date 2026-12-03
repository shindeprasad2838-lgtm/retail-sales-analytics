# Retail Sales & Customer Behavior Analytics

## Project Overview
End-to-end retail analytics project demonstrating practical SQL, Python, data cleaning, exploratory analysis, and business insights. Uses synthetic data generated with a fixed random seed for reproducibility.

## Technology Stack
- **MySQL 8.0** — relational database with proper normalization
- **Python 3.14.3** — primary analysis language
- **Pandas** — data manipulation and analysis
- **NumPy** — numerical computing
- **Matplotlib** — data visualization
- **MySQL Connector/Python** — database connectivity
- **Git and GitHub** — version control and portfolio publishing

## Project Structure
```
retail-sales-customer-analytics/
├── data/                     # Generated synthetic datasets (CSV)
│   ├── customers.csv         # 500 customers across 5 regions
│   ├── products.csv          # 100 products across 10 categories
│   ├── orders.csv            # 2000 orders with status
│   ├── order_items.csv       # 6016 line items linking orders and products
│   └── regions.csv           # 5 regions with sales targets
├── reports/                  # Generated charts and analysis outputs
│   ├── sales_by_category.png
│   ├── sales_by_region.png
│   ├── top_customers.png
│   └── monthly_trend.png
├── scripts/                  # Python and SQL scripts
│   ├── generate_data.py      # Phase 2: Synthetic data generation
│   ├── setup_mysql.py        # Phase 3: MySQL database initialization
│   └── analyze_data.py       # Phase 4: Python analysis and charts
├── sql/                      # SQL query scripts
│   ├── queries.sql           # All SQL queries implemented
│   └── schema.sql            # Database schema with tables and keys
├── .gitignore               # Git exclusion rules
├── CLAUDE.md                # Claude Code development instructions
├── PROJECT_STATUS.md        # Project progress tracking
└── README.md                # This file
```

## Data Description

### Customers (500 records)
- `customer_id` — Unique identifier (1-500)
- `name` — Customer name
- `email` — Email address (unique)
- `region_id` — Foreign key to regions table (1-5)
- `signup_date` — Date customer signed up (2021-2025)

### Products (100 records)
- `product_id` — Unique identifier (1-100)
- `name` — Product name
- `category` — Product category (Electronics, Clothing, etc.)
- `price` — Unit price ($10.21 - $318.02)
- `stock` — Inventory stock level (5-500)

### Orders (2000 records)
- `order_id` — Unique identifier (1-2000)
- `customer_id` — Foreign key to customers (1-500)
- `order_date` — Date order was placed
- `total_amount` — Total order value
- `status` — Order status (completed, cancelled, returned)

### Order Items (6016 records)
- `item_id` — Unique identifier
- `order_id` — Foreign key to orders
- `product_id` — Foreign key to products
- `quantity` — Number of units purchased
- `unit_price` — Price per unit at time of purchase
- `total_price` — Line item total (quantity × unit_price)

### Regions (5 records)
- `region_id` — Unique identifier (1-5)
- `region_name` — Region name (North, South, East, West, Central)
- `sales_target` — Annual sales target for region

## SQL Concepts Implemented

### Tables and Keys
- Primary keys on all tables
- Foreign key constraints for referential integrity
- Indexes on frequently queried columns

### Joins
- **INNER JOIN**: Orders with customers, order items with products
- **LEFT JOIN**: Including all orders even without matching customers
- **Self-join potential**: Customer order history comparison

### Aggregation
- `SUM()`, `COUNT()`, `AVG()`, `MIN()`, `MAX()`
- Grouping by category, region, customer
- Filtering aggregated results with `HAVING`

### Subqueries
- Finding customers above average spend
- Products with sales above category median

### CTEs (Common Table Expressions)
- Recursive price ranking within categories
- Running total calculations for customer lifetime value

### CASE Statements
- Order status categorization
- Price tier classification (budget, mid-range, premium)
- Region performance bands

### Window Functions
- `ROW_NUMBER()` for top-N per category
- `RANK()` for dense ranking of customers
- `SUM() OVER()` for running totals
- `LAG()` / `LEAD()` for period-over-period comparison

## Python Analysis Features

### Data Loading
- CSV file ingestion with Pandas
- Automatic reports directory creation
- Missing data handling

### Data Cleaning
- Type validation and conversion
- Referential integrity checks
- Outlier detection using IQR method

### Exploratory Analysis
- Descriptive statistics (mean, median, std dev)
- Sales by category and region
- Customer segmentation by spend
- Product price distribution analysis

### NumPy Numerical Analysis
- Price distribution statistics
- Quantity analysis
- Outlier detection

### Matplotlib Visualizations
1. **sales_by_category.png** — Bar chart of total sales by product category
2. **sales_by_region.png** — Pie chart of sales distribution by region
3. **top_customers.png** — Horizontal bar chart of top 10 customers
4. **monthly_trend.png** — Line chart of order amounts over time

## How to Run

### Prerequisites
```bash
# Install Python dependencies
python -m pip install pandas numpy matplotlib mysql-connector-python

# Or use the project's virtual environment
cd C:/path/to/retail-sales-customer-analytics
.\.venv\Scripts\activate
pip install -r requirements.txt  # (if requirements file exists)
```

### Phase 2 — Generate Data
```bash
python generate_data.py
# Generates data/ directory with all CSV files
```

### Phase 3 — MySQL Setup (Optional but recommended)
```bash
python setup_mysql.py
# Creates database and loads data into MySQL
# Requires MySQL server running and retail_user credentials
```

### Phase 4 — Python Analysis
```bash
python analyze_data.py
# Performs analysis using CSV data
# Generates charts in reports/ directory

# OR with MySQL connection:
MYSQL_USER=retail_user MYSQL_PASSWORD=Retail2024! python analyze_data.py
# Connects to MySQL and verifies data integrity
```

### Phase 5 — Testing
```bash
# Run tests (when test files are added)
python -m pytest tests/
```

## Key Findings (Synthetic Data)

| Metric | Value |
|--------|-------|
| Total Sales | $3,624,603.55 |
| Total Orders | 2,000 (5% cancelled) |
| Total Order Items | 6,016 |
| Average Order Value | ~$395 (completed orders) |
| Highest Revenue Category | Automotive ($899,932.17) |
| Highest Revenue Region | Central ($802,170.61) |
| Top Customer Spend | Kate Thomas ($301,563.86) |
| Mean Product Price | $109.07 |
| Median Product Price | $97.59 |

## Note on Synthetic Data
All data in this project is synthetically generated using Python with a fixed random seed (42) for reproducibility. Any similarities to real-world data are coincidental. This project is intended for educational, portfolio, and demonstration purposes.

## License
This project is open source and available on GitHub. Generated data can be regenerated at any time using `generate_data.py` with seed 42.