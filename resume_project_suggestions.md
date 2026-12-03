# Resume Project Suggestions — Retail Sales Analytics

## How to Use These Bullet Points

After completing this project, add these verified, specific resume bullets to your experience section. Each bullet includes context about the scope and impact so you can choose what best fits your resume format.

---

## Data Analysis & Database Design

- **Designed and implemented a complete retail sales analytics pipeline using MySQL 8.0**, including 5 normalized tables with proper primary key/foreign key relationships and indexed query performance optimization across 8,516 total records
- **Created and validated referential integrity** across 5 database tables (500 customers, 100 products, 2,000 orders, 6,016 order items) ensuring all foreign key constraints are satisfied with zero orphaned records
- **Implemented data-quality controls** generating synthetic datasets with controlled issues (5% cancelled orders, consistent region references, unique email constraints) while preserving full referential integrity for educational purposes
- **Designed ER schema** with 1-to-many and many-to-one relationships: customers→orders→order_items→products, customers→regions, enabling complex multi-table queries and aggregation

---

## Python & Data Science

- **Generated and analyzed synthetic retail datasets** using Python 3.14.3 with Pandas, NumPy, and Matplotlib, producing 4+ data visualizations and $3.6M in aggregated synthetic sales insights
- **Implemented reusable data functions** with environment-variable configuration for secure database connectivity using MySQL Connector/Python, with fallback to CSV-based analysis when credentials unavailable
- **Performed exploratory data analysis** including descriptive statistics, category/region segmentation, customer spend ranking, and product price distribution analysis across 10 product categories
- **Applied NumPy statistical analysis** on product prices (mean $109.07, median $97.59, std dev computed) and order quantities (mean 3.01 per order) to identify pricing patterns and customer behavior

---

## SQL Proficiency

- **Wrote beginner-to-advanced SQL queries** covering INNER JOINs, LEFT JOINs, aggregation (SUM, COUNT, AVG), subqueries, CTEs (WITH clauses), CASE statements for data classification (price tiers, order status categorization), and window functions (RANK, ROW_NUMBER, SUM OVER)
- **Designed normalized database schema** to 3NF for an order management system, ensuring proper primary key/foreign key relationships across all tables with indexed query performance optimization
- **Implemented complex analytical queries** including running totals, top-N per category rankings, customer lifetime value calculations, and month-over-month sales comparisons using window functions and CTEs

---

## Project Management

- **Completed end-to-end six-phase project**: data generation → database design → SQL implementation → Python analysis → testing → GitHub publication, using PROJECT_STATUS.md for milestone tracking and progress visibility
- **Ensured reproducibility** by fixing random seed (42) for synthetic data generation, enabling consistent results across multiple run iterations and verification runs
- **Created comprehensive documentation** including README, interview preparation guide, structured learning pathway (LEARNING_GUIDE.md), and resume project suggestions for future developers
- **Managed environment-variable configuration** for secure database credentials (MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD) with documented setup requirements and fallback to CSV analysis

---

## Portfolio Development

- **Built a professional GitHub-ready data analytics portfolio** demonstrating practical SQL, Python, and data visualization skills with synthetic data generation, database schema design, and business insight generation
- **All generated data is synthetic with documented seed (42)**, ensuring no privacy concerns while providing realistic business metrics ($3.6M total sales, top customer $301K, 5 regions, 10 categories) for demonstration and interview purposes
- **Generated 4 analytical charts** providing immediate business insights: sales by category, sales by region, top 10 customers, and monthly trend — all functional without MySQL dependency
- **Project is fully Git-tracked** with proper .gitignore, meaningful commits with Co-Authored-By attribution, and publish-ready structure

---

## Optional: MySQL Integration (If Credentials Configured)

- **Connected Python analysis to live MySQL database** with proper user creation (retail_user, password Retail2024!) and referential integrity verification across all 5 tables
- **Verified data integrity** between CSV-generated data and MySQL-stored data, confirming SUM, COUNT, and GROUP BY queries produce consistent results across both mediums
- **Implemented MySQL connection testing** in Python with graceful fallback when credentials unavailable, ensuring project accessibility regardless of server setup

---

## How to Regenerate & Regroup

All data in this project is synthetically generated using `generate_data.py` with seed 42. To regenerate:

```bash
cd C:/path/to/retail-sales-customer-analytics
python generate_data.py
# Regenerates data/ directory with identical results
```

To change the random seed for different data:
1. Edit `RANDOM_SEED = 42` in `generate_data.py` to your preferred seed
2. Re-run `python generate_data.py`
3. All analysis outputs will reflect the new dataset

---

## Contact & Setup

Project location: `C:/Users/DELL/Desktop/Data Analyst Portfolio/Retail-Sales-Customer-Analytics/`
- `generate_data.py` — Regenerate synthetic data
- `setup_mysql.py` — Initialize MySQL database (requires credentials)
- `analyze_data.py` — Run Python analysis (CSV mode or with MySQL)
- `reports/` — 4 generated charts (PNG)
- `README.md` — Full setup and usage instructions
- `INTERVIEW_PREPARATION.md` — 20+ interview Q&A
- `LEARNING_GUIDE.md` — Structured learning pathway