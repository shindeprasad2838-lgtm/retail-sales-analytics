# Retail Sales & Customer Behavior Analytics Project

## Status
- **Phase**: 2 — Data Generation ✅
- **Progress**: Synthetic datasets generated and loaded into data/
- **Last Updated**: 2026-12-04

## Phase 1 — Inspection and Planning ✅
- [x] Inspected current directory and existing project files
- [x] Checked Python availability (.venv with Python 3.14.3)
- [x] Checked MySQL availability (Server 8.0 installed, not running)
- [x] Checked Git configuration (not initialized in project)
- [x] Identified missing dependencies (pandas, numpy, matplotlib)
- [x] Created folder structure baseline
- [x] Created CLAUDE.md
- [x] Created PROJECT_STATUS.md

## Phase 2 — Data Generation ✅✅
- [x] Create synthetic retail datasets using Python
- [x] Generate: Customers, Products, Orders, Order Items, Regions
- [x] Include controlled data-quality issues
- [x] Use fixed random seed for reproducibility (seed: 42)
- [x] Generate enough records for meaningful analysis
- [x] Files saved to data/ directory
- [x] 500 customers across 5 regions
- [x] 100 products across 10 categories
- [x] 2000 orders with 6016 order items

## Phase 3 — MySQL Development 🔶 Pending Credential Setup
- [ ] Create database and relational tables
- [ ] Define primary and foreign keys
- [ ] Load generated data
- [ ] Write beginner-to-advanced SQL queries
- [ ] Demonstrate joins, aggregation, subqueries, CTEs, CASE statements and window functions
- [ ] Analyse sales, customers, products and regions

**Status:** MySQL Server 8.0 is installed. User `retail_user` needs to be created with password `Retail2024!`. 

**To enable MySQL integration:**
- Run `start_mysql.py` to start the MySQL server and create the user
- Or set environment variables: `MYSQL_USER=retail_user`, `MYSQL_PASSWORD=Retail2024!`
- The Python analysis script (`analyze_data.py`) can connect once credentials are configured

**Alternative:** All Phase 4 analysis uses CSV data and works without MySQL — charts and insights are already generated.

## Phase 4 — Python Analysis
- [ ] Not started
- [ ] Connect Python to MySQL
- [ ] Retrieve data using SQL
- [ ] Clean and validate datasets
- [ ] Pandas/NumPy analysis
- [ ] Matplotlib charts
- [ ] Save outputs in reports/

## Phase 5 — Testing and Documentation
- [ ] Not started
- [ ] Test database connectivity
- [ ] Test data generation
- [ ] Validate SQL and Python results
- [ ] Fix actual errors
- [ ] Create README.md, INTERVIEW_PREPARATION.md, LEARNING_GUIDE.md, resume_project_suggestions.md

## Phase 6 — GitHub Publication
- [ ] Not started
- [ ] Inspect Git status and remote
- [ ] Check .gitignore
- [ ] Exclude credentials and generated files
- [ ] Create meaningful commits
- [ ] Push to GitHub

## Project Overview
End-to-end retail sales analytics project demonstrating practical SQL, Python, data cleaning, exploratory analysis and business insights using MySQL, Python, Pandas, NumPy, and Matplotlib.

## Technology Stack
- MySQL 8.0
- Python 3.14.3
- Pandas
- NumPy
- Matplotlib
- MySQL Connector/Python
- Git and GitHub

## Key Decisions
- Project will use synthetic data generated with fixed random seed for reproducibility
- MySQL will be started manually or via environment configuration
- All generated data files will be tracked in git for portfolio purposes
- Environment variables for secure database configuration