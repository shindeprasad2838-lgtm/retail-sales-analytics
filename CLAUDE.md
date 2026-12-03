# Claude Code Instructions — Retail Sales Analytics

## Project Overview
End-to-end retail sales & customer behavior analytics project using MySQL and Python.

## Development Phases
Follow the phases in order. Do not skip or reorder.

### Phase 1 — Inspection and Planning
- Inspect current directory, Python and MySQL availability
- Check Git configuration and repository status
- Create folder structure, CLAUDE.md, PROJECT_STATUS.md
- Identify missing dependencies
- **Update PROJECT_STATUS.md after each phase**

### Phase 2 — Data Generation
- Create synthetic retail datasets using Python
- Include: Customers, Products, Orders, Order Items, Regions
- Generate enough records for meaningful analysis
- Include controlled data-quality issues, preserve referential integrity
- Use fixed random seed so results can be reproduced
- **Run: `! python generate_data.py`** to generate data

### Phase 3 — MySQL Development
- Create database and relational tables
- Define primary and foreign keys
- Load generated data
- Write beginner-to-advanced SQL queries
- Demonstrate: joins, aggregation, subqueries, CTEs, CASE statements, window functions
- Analyse sales, customers, products and regions

### Phase 4 — Python Analysis
- Connect Python to MySQL
- Retrieve data using SQL
- Clean and validate datasets
- Use Pandas and NumPy for analysis
- Create charts using Matplotlib
- Save outputs in reports/

### Phase 5 — Testing and Documentation
- Test database connectivity
- Test data generation
- Validate SQL and Python results
- Fix actual errors
- Create README.md
- Create INTERVIEW_PREPARATION.md
- Create LEARNING_GUIDE.md
- Create resume_project_suggestions.md

### Phase 6 — GitHub Publication
- Inspect Git status and remote
- Check .gitignore
- Exclude credentials and unnecessary generated files
- Create meaningful commits
- Push to GitHub only when correct repository and authentication available
- Never overwrite another repository

## Quick Start Commands
```bash
# Generate data
! python generate_data.py

# Start MySQL server (if not running)
# Then create database and tables via MySQL CLI or Python

# Run Python analysis
! python analyze_data.py
```

## Dependencies
Install with:
```bash
"C:/Users/DELL/Desktop/Data Analyst Portfolio/Retail-Sales-Customer-Analytics/.venv/Scripts/python.exe" -m pip install pandas numpy matplotlib mysql-connector-python
```

## Environment Variables
Configure in `.env` file:
- `MYSQL_HOST` — default: `localhost`
- `MYSQL_PORT` — default: `3306`
- `MYSQL_USER` — default: `retail_user`
- `MYSQL_PASSWORD` — default: `Retail2024!`
- `MYSQL_DATABASE` — default: `retail_analytics`

## Git Workflow
- Create feature branches for each phase
- Commit with: `Co-Authored-By: Claude Code <noreply@anthropic.com>`
- Pull requests must pass tests before merge

## Notes
- Never fabricate findings or metrics
- Clearly identify synthetic data
- Never expose API keys or database passwords
- Do not modify existing resume
- Do not push credentials or private information