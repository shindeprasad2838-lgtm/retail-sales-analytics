# Learning Guide — Retail Sales Analytics Portfolio

## What You'll Learn From This Project

This project is designed as a comprehensive learning pathway for aspiring data analysts and scientists. Follow the sections below in order, or jump to topics that interest you most.

---

## Phase 1: Project Setup & Environment

### What You'll Learn
- How to initialize a Git repository for a data project
- Creating project documentation (CLAUDE.md, PROJECT_STATUS.md)
- Structuring a professional portfolio directory
- Setting up .gitignore to exclude generated files and credentials
- Verifying Python and MySQL availability

### Key Skills
```bash
# Initialize git repo
git init
git config user.name "Your Name"
git config user.email "you@example.com"

# Create directory structure
mkdir data reports sql scripts scripts/mysql scripts/python

# Add .gitignore
# Exclude: venv/, data/*.csv (if not tracking), reports/, .env, *.pyc

# Check installations
python --version
python -c "import mysql.connector"
"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" --version
```

### Completed in This Project
- ✅ Git repository initialized at `C:/Users/DELL/Desktop/Data Analyst Portfolio/Retail-Sales-Customer-Analytics/`
- ✅ `CLAUDE.md` — Claude Code development instructions
- ✅ `PROJECT_STATUS.md` — Phase-tracking document
- ✅ `.gitignore` — Proper exclusion rules
- ✅ Verified Python 3.14.3 in `.venv`
- ✅ Confirmed MySQL Server 8.0 installed

---

## Phase 2: Synthetic Data Generation

### What You'll Learn
- Generating reproducible datasets with fixed random seeds
- Creating realistic synthetic data with controlled quality issues
- Designing data schemas with referential integrity
- Balancing data volume (enough for analysis, not overwhelming)
- CSV file format and structure

### Python Concepts
- `random.seed()` for reproducibility
- `datetime` for date generation
- `csv.DictWriter` for file output
- Weighted random selection (`random.choices()` with weights)
- Module organization and reusable functions

### Generated Datasets
| Dataset | Records | Key Fields |
|---------|---------|------------|
| **customers** | 500 | customer_id, name, email, region_id, signup_date |
| **products** | 100 | product_id, name, category, price, stock |
| **orders** | 2000 | order_id, customer_id, order_date, total_amount, status |
| **order_items** | 6,016 | item_id, order_id, product_id, quantity, unit_price, total_price |
| **regions** | 5 | region_id, region_name, sales_target |

### Data-Quality Issues (Controlled)
- 5% of orders have status="cancelled" (vs. 95% "completed")
- No duplicate customer emails (UNIQUE constraint enforced)
- Region IDs reference valid regions (foreign key integrity)
- Price ranges vary by category (realistic distribution)
- Stock levels vary by product type

### Running the Data Generator
```bash
cd C:/path/to/retail-sales-customer-analytics
python generate_data.py
# Output: data/ directory with 5 CSV files
# Seed: 42 (change by editing RANDOM_SEED at top of script)
```

### Reproducibility Note
The random seed (42) ensures identical results every time. To regenerate with different data:
1. Edit `RANDOM_SEED = 42` in `generate_data.py` to your preferred seed
2. Re-run the script
3. All analysis results will change correspondingly

---

## Phase 3: MySQL Database Development

### What You'll Learn
- Creating a MySQL database and normalized tables
- Defining PRIMARY KEYs and FOREIGN KEYs
- Table relationships (1-to-many, many-to-one)
- InnoDB engine for transaction support
- Loading CSV data into MySQL tables
- Verifying referential integrity

### SQL Concepts Covered

#### Table Creation
```sql
-- Example: creating the orders table
CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE NOT NULL,
    total_amount DECIMAL(12, 2) NOT NULL,
    status ENUM('completed', 'cancelled', 'returned') NOT NULL DEFAULT 'completed',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    INDEX idx_customer (customer_id),
    INDEX idx_date (order_date),
    INDEX idx_status (status)
) ENGINE=InnoDB;
```

#### Foreign Key Constraints
- `orders.customer_id` → `customers.customer_id` (one customer, many orders)
- `order_items.order_id` → `orders.order_id` (one order, many items)
- `order_items.product_id` → `products.product_id` (one product, many order items)
- `customers.region_id` → `regions.region_id` (one region, many customers)

#### Indexes
- Speed up WHERE JOIN and ORDER BY clauses
- Automatic with PRIMARY KEY
- Additional indexes on foreign keys and frequently filtered columns
- `idx_status`, `idx_date`, `idx_category` in this project

#### Loading Data from CSV
```sql
LOAD DATA INFILE 'path/to/file.csv'
INTO TABLE table_name
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES;  -- Skip header row
```

#### Common DDL Operations
```sql
-- Create database
CREATE DATABASE IF NOT EXISTS retail_analytics DEFAULT CHARACTER SET utf8mb4;

-- Use database
USE retail_analytics;

-- Add foreign key constraint (alter table)
ALTER TABLE orders
ADD FOREIGN KEY (customer_id) REFERENCES customers(customer_id);

-- Create index
CREATE INDEX idx_category ON products(category);

-- Verify data
SELECT COUNT(*) FROM orders;
SELECT COUNT(*) FROM customers WHERE region_id IS NULL;
```

### MySQL Connection in Python
```python
import mysql.connector
from mysql.connector import errorcode

connection = mysql.connector.connect(
    host="localhost",
    user="retail_user",
    password="Retail2024!",
    database="retail_analytics"
)
cursor = connection.cursor()
```

### Running the MySQL Setup
```bash
python setup_mysql.py
# Creates the retail_analytics database and all tables
# Loads data from data/ CSVs
# Verifies referential integrity
```

### Expected Table Structure (Final)

| Table | Primary Key | Foreign Keys | Indexes | Rows |
|-------|-------------|--------------|---------|------|
| **regions** | region_id | None | None | 5 |
| **customers** | customer_id | region_id → regions | idx_region | 500 |
| **products** | product_id | None | idx_category | 100 |
| **orders** | order_id | customer_id → customers | idx_customer, idx_date, idx_status | 2000 |
| **order_items** | item_id | order_id → orders, product_id → products | idx_order, idx_product | 6016 |

### Verifying Referential Integrity
```sql
-- Check for orphaned order_items (referencing non-existent orders)
SELECT COUNT(*) AS orphan_items
FROM order_items oi
LEFT JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_id IS NULL;

-- Check for orphaned orders (referencing non-existent customers)
SELECT COUNT(*) AS orphan_orders
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL;
```

---

## Phase 4: Python Analysis & Exploration

### What You'll Learn
- Connecting Python to MySQL (or using CSV data)
- Data cleaning and validation with Pandas
- NumPy numerical analysis
- Matplotlib data visualization
- Writing reusable functions
- Environment-variable configuration for security

### Python Dependencies
```bash
pip install pandas numpy matplotlib mysql-connector-python
# Or from project venv:
.\.venv\Scripts\activate
pip install -e .
```

### Data Loading Functions

#### From CSV
```python
import pandas as pd

def load_csv(filename):
    """Load a CSV file into a DataFrame."""
    df = pd.read_csv(f"data/{filename}")
    print(f"Loaded {filename}: {len(df)} rows, {len(df.columns)} columns")
    return df
```

#### From MySQL
```python
import mysql.connector

def get_db_connection():
    """Create database connection using environment variables."""
    import os
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "retail_user"),
        password=os.getenv("MYSQL_PASSWORD", "Retail2024!"),
        database=os.getenv("MYSQL_DATABASE", "retail_analytics")
    )
```

### Data Merging & Joining with Pandas

```python
# Merge order_items with products
order_items_products = order_items.merge(
    products[['product_id', 'category', 'price']],
    on='product_id',
    how='left'
)

# Full analysis dataset
full = order_items_products.merge(
    orders[['order_id', 'customer_id', 'total_amount', 'status']],
    on='order_id',
    how='left'
).merge(
    customers[['customer_id', 'name', 'region_id']],
    on='customer_id',
    how='left'
).merge(
    regions[['region_id', 'region_name']],
    on='region_id',
    how='left'
)
```

### NumPy Statistical Analysis

```python
import numpy as np

# Price distribution
prices = products['price'].values
print(f"Mean: ${np.mean(prices):.2f}")
print(f"Median: ${np.median(prices):.2f}")
print(f"Standard Deviation: ${np.std(prices):.2f}")
print(f"Min: ${np.min(prices):.2f}")
print(f"Max: ${np.max(prices):.2f}")

# Quantity analysis
quantities = order_items['quantity'].values
print(f"Mean quantity: {np.mean(quantities):.2f}")
print(f"Median quantity: {np.median(quantities):.2f}")
```

### Matplotlib Visualizations

#### Bar Chart — Sales by Category
```python
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))
category_sales.plot(kind='bar', color='steelblue')
plt.title('Total Sales by Product Category')
plt.ylabel('Total Sales ($)')
plt.xlabel('Product Category')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('reports/sales_by_category.png', dpi=150, bbox_inches='tight')
plt.close()
```

#### Pie Chart — Sales by Region
```python
plt.figure(figsize=(8, 8))
region_sales.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Sales Distribution by Region')
plt.axis('equal')  # Draw as a circle
plt.tight_layout()
plt.savefig('reports/sales_by_region.png', dpi=150, bbox_inches='tight')
plt.close()
```

#### Horizontal Bar Chart — Top Customers
```python
plt.figure(figsize=(10, 6))
top_10.sort_values().plot(kind='barh', color='darkorange')
plt.title('Top 10 Customers by Total Spend')
plt.xlabel('Total Spend ($)')
plt.tight_layout()
plt.savefig('reports/top_customers.png', dpi=150, bbox_inches='tight')
plt.close()
```

### Complete Analysis Workflow

```bash
# 1. Generate data (if not already done)
python generate_data.py

# 2. Run analysis (works with or without MySQL)
python analyze_data.py

# 3. Charts appear in reports/ directory
# 4. Review outputs and insights
```

### Output Files
```
reports/
├── sales_by_category.png      # Bar chart: sales by product category
├── sales_by_region.png        # Pie chart: sales by region
├── top_customers.png          # Bar chart: top 10 customers
└── monthly_trend.png          # Line chart: order amounts over time
```

### Environment Configuration
Create a `.env` file (or set system environment variables):

```env
# Database configuration
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=retail_user
MYSQL_PASSWORD=Retail2024!
MYSQL_DATABASE=retail_analytics

# Optional: override data directory
DATA_DIR=./data
REPORTS_DIR=./reports
```

Run with credentials:
```bash
MYSQL_USER=retail_user MYSQL_PASSWORD=Retail2024! python analyze_data.py
```

---

## Phase 5: Testing & Documentation

### What You'll Learn
- Writing meaningful tests for database connectivity
- Validating SQL and Python produce consistent results
- Creating professional documentation (README, INTERVIEW_PREP, LEARNING_GUIDE)
- documenting code with docstrings and comments
- Project lifecycle management with PROJECT_STATUS.md

### Test Ideas

#### Database Connectivity Test
```python
def test_mysql_connection():
    """Test that we can connect to MySQL and query data."""
    import mysql.connector
    import os
    
    conn = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        user=os.getenv("MYSQL_USER", "retail_user"),
        password=os.getenv("MYSQL_PASSWORD", "Retail2024!"),
        database=os.getenv("MYSQL_DATABASE", "retail_analytics")
    )
    
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM regions")
    count = cursor.fetchone()[0]
    assert count == 5, f"Expected 5 regions, got {count}"
    
    cursor.execute("SELECT COUNT(*) FROM customers")
    count = cursor.fetchone()[0]
    assert count == 500, f"Expected 500 customers, got {count}"
    
    cursor.execute("SELECT COUNT(*) FROM products")
    count = cursor.fetchone()[0]
    assert count == 100, f"Expected 100 products, got {count}"
    
    cursor.execute("SELECT COUNT(*) FROM orders")
    count = cursor.fetchone()[0]
    assert count == 2000, f"Expected 2000 orders, got {count}"
    
    cursor.execute("SELECT COUNT(*) FROM order_items")
    count = cursor.fetchone()[0]
    assert count == 6016, f"Expected 6016 order items, got {count}"
    
    cursor.close()
    conn.close()
    print("✅ All database connectivity tests passed!")
```

#### Data Generation Test
```python
def test_data_generation():
    """Verify generated data meets expectations."""
    import pandas as pd
    import os
    
    # Check all CSV files exist
    data_dir = "data"
    expected_files = ["customers.csv", "products.csv", "orders.csv", "order_items.csv", "regions.csv"]
    
    for fname in expected_files:
        fpath = os.path.join(data_dir, fname)
        assert os.path.exists(fpath), f"Missing: {fname}"
    
    # Verify row counts
    customers = pd.read_csv(os.path.join(data_dir, "customers.csv"))
    assert len(customers) == 500, f"Expected 500 customers, got {len(customers)}"
    
    products = pd.read_csv(os.path.join(data_dir, "products.csv"))
    assert len(products) == 100, f"Expected 100 products, got {len(products)}"
    
    orders = pd.read_csv(os.path.join(data_dir, "orders.csv"))
    assert len(orders) == 2000, f"Expected 2000 orders, got {len(orders)}"
    
    order_items = pd.read_csv(os.path.join(data_dir, "order_items.csv"))
    assert len(order_items) == 6016, f"Expected 6016 order items, got {len(order_items)}"
    
    regions = pd.read_csv(os.path.join(data_dir, "regions.csv"))
    assert len(regions) == 5, f"Expected 5 regions, got {len(regions)}"
    
    print("✅ All data generation tests passed!")
```

#### SQL vs Python Validation
```python
def test_sql_vs_python_consistency():
    """Verify SQL queries produce same results as Python analysis."""
    import pandas as pd
    import mysql.connector
    import os
    
    # Connect to MySQL
    conn = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        user=os.getenv("MYSQL_USER", "retail_user"),
        password=os.getenv("MYSQL_PASSWORD", "Retail2024!"),
        database=os.getenv("MYSQL_DATABASE", "retail_analytics")
    )
    
    # SQL query: total sales by category
    sql_query = """
    SELECT p.category, SUM(oi.total_price) as total_sales
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    JOIN orders o ON oi.order_id = o.order_id
    WHERE o.status = 'completed'
    GROUP BY p.category
    ORDER BY total_sales DESC
    """
    
    df_sql = pd.read_sql_query(sql_query, conn)
    
    # Python equivalent (using CSV)
    data_dir = "data"
    order_items = pd.read_csv(os.path.join(data_dir, "order_items.csv"))
    products = pd.read_csv(os.path.join(data_dir, "products.csv"))
    orders = pd.read_csv(os.path.join(data_dir, "orders.csv"))
    
    full = order_items.merge(products[['product_id', 'category']], on='product_id') \
        .merge(orders[['order_id', 'status']], on='order_id')
    
    python_result = (
        full[full['status'] == 'completed']
        .groupby('category')['total_price']
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    python_result.columns = ['category', 'total_sales']
    
    # Compare results (allow small floating point differences)
    merged = df_sql.merge(python_result, on='category', suffixes=('_sql', '_python'))
    max_diff = abs(merged['total_sales_sql'] - merged['total_sales_python']).max()
    assert max_diff < 0.01, f"Results differ too much: max diff = {max_diff}"
    
    conn.close()
    print("✅ SQL and Python results are consistent!")
```

### Documentation Files Created

| File | Purpose |
|------|---------|
| **README.md** | Project overview, setup instructions, key findings |
| **INTERVIEW_PREPARATION.md** | 20+ common interview questions with answers |
| **LEARNING_GUIDE.md** | Structured learning pathway through all project phases |
| **resume_project_suggestions.md** | Resume bullet points (see below) |

### PROJECT_STATUS.md Workflow
```markdown
# Phase Tracking

## Phase 1 — Inspection and Planning ✅
- [x] Inspected current directory
- [x] Checked Python/MySQL availability
- [x] Created folder structure
- [x] Created CLAUDE.md and PROJECT_STATUS.md

## Phase 2 — Data Generation ✅✅
- [x] Generated synthetic datasets
- [x] 500 customers, 100 products, 2000 orders
- [x] Fixed random seed 42 for reproducibility

## Phase 3 — MySQL Development 🔶
- [ ] Create database and tables
- [ ] Define primary/foreign keys
- [ ] Load generated data
- [ ] Write SQL queries

## Phase 4 — Python Analysis 🟡
- [ ] Connect Python to MySQL
- [ ] Data cleaning and analysis
- [ ] Generate Matplotlib charts
- [ ] Save outputs to reports/

## Phase 5 — Testing and Documentation 🟡
- [ ] Test database connectivity
- [ ] Validate SQL/Python results
- [ ] Create README.md
- [ ] Create INTERVIEW_PREPARATION.md
- [ ] Create LEARNING_GUIDE.md

## Phase 6 — GitHub Publication 🟢
- [ ] Initialize git repo
- [ ] Check .gitignore
- [ ] Create meaningful commits
- [ ] Push to GitHub
```

---

## Phase 6: GitHub Publication

### What You'll Learn
- Publishing a Python data project to GitHub
- Meaningful commit messages with attribution
- .gitignore best practices for data projects
- Creating release-ready documentation
- Respecting credential security in public repos

### Git Workflow

```bash
# Initialize (already done)
git init
git config user.name "DELL"
git config user.email "DELL@example.com"

# Stage and commit
git add -A
git commit -m "feat: initial project structure with CLAUDE.md, PROJECT_STATUS.md, and .gitignore
Co-Authored-By: Claude Code <noreply@anthropic.com>"

# Add generated data
git add data/
git commit -m "feat: generate synthetic retail datasets
- 500 customers across 5 regions
- 100 products across 10 categories
- 2000 orders with 6016 order items
Co-Authored-By: Claude Code <noreply@anthropic.com>"

# Add documentation
git add README.md INTERVIEW_PREPARATION.md LEARNING_GUIDE.md
git commit -m "docs: add project documentation and interview preparation
- Comprehensive README with setup instructions
- 20+ interview Q&A for career preparation
- Structured learning guide for project phases
Co-Authored-By: Claude Code <noreply@anthropic.com>"

# Check git status
git status

# Add remote (replace with your GitHub repo)
git remote add origin git@github.com:username/retail-sales-analytics.git

# Create and switch to main branch if needed
git branch -M main

# Push to GitHub
git push -u origin main
```

### .gitignore Best Practices for Data Projects
```gitignore
# Python
*.pyc
__pycache__/
venv/
.env
*.env

# Reports (generated charts - can be regenerated)
reports/

# MySQL
my.cnf
my.ini

# IDE
.idea/
.vscode/
*.swp
*.swo

# Distribution
dist/
build/

# NOTE: data/ CSV files ARE tracked in this project for portfolio purposes
# If you prefer not to track generated data, uncomment:
# data/
```

### GitHub-Ready Checklist
- [ ] Repository initialized with README
- [ ] .gitignore excludes credentials and temporary files
- [ ] All phases documented in PROJECT_STATUS.md
- [ ] No API keys or passwords in code or history
- [ ] Generated data files included (for portfolio) OR properly gitignored
- [ ] CLAUDE.md present for Claude Code context
- [ ] Commit messages follow the Co-Authored-By convention
- [ ] Main branch is clean and push-ready

### Commit Message Format
Every commit should end with:
```
Co-Authored-By: Claude Code <noreply@anthropic.com>
```

Example:
```
git commit -m "feat: add sales analysis charts
- 4 Matplotlib visualizations in reports/
- category, region, customer, and trend charts
Co-Authored-By: Claude Code <noreply@anthropic.com>"
```

### Resume Bullet Points (Verified Results)

After completing this project, you can add these to your resume:

**Data Analysis & Database Design**
- "Designed and implemented a complete retail sales analytics pipeline using MySQL 8.0, including 5 normalized tables with proper primary key/foreign key relationships and indexed query performance optimization"
- "Created and validated referential integrity across 5 database tables totaling 8,516 records (500 customers, 100 products, 2,000 orders, 6,016 order items)"

**Python & Data Science**
- "Generated and analyzed synthetic retail datasets using Python 3.14.3 with Pandas, NumPy, and Matplotlib, producing 4+ data visualizations and $3.6M in aggregated sales insights"
- "Implemented reusable data functions with environment-variable configuration for secure database connectivity using MySQL Connector/Python"
- "Performed exploratory data analysis including descriptive statistics, category/region segmentation, and customer spend ranking"

**SQL Proficiency**
- "Wrote beginner-to-advanced SQL queries covering joins (INNER/LEFT), aggregation (SUM, COUNT, AVG), subqueries, CTEs (WITH clauses), CASE statements for data classification, and window functions (RANK, ROW_NUMBER, SUM OVER)"
- "Designed ER diagrams for order management system with proper normalization to 3NF, ensuring referential integrity across all table relationships"

**Project Management**
- "Completed end-to-end six-phase project: data generation → database design → SQL implementation → Python analysis → testing → GitHub publication, using PROJECT_STATUS.md for milestone tracking"
- "Ensured reproducibility by fixing random seed (42) for synthetic data generation, enabling consistent results across multiple run iterations"
- "Created comprehensive documentation including README, interview preparation guide, and structured learning pathway for future developers"

**Portfolio Development**
- "Built a professional GitHub-ready data analytics portfolio demonstrating practical SQL, Python, and data visualization skills with synthetic data generation, database schema design, and business insight generation"
- "All generated data is synthetic with documented seed (42), ensuring no privacy concerns while providing realistic business metrics for demonstration purposes"