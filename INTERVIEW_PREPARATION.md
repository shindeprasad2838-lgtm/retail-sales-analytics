# Interview Preparation — Retail Sales Analytics Portfolio

## Common Interview Questions & Talking Points

### 1. "Walk me through your project."

**Key points to cover:**
- Project goal: End-to-end retail sales analytics from data generation to insights
- Technology choices: MySQL for data storage, Python for analysis, Matplotlib for visualization
- Phases completed: Data generation (synthetic with seed 42), database design, SQL queries, Python analysis, chart generation
- Outcomes: 500 customers, 100 products, 2000 orders, 6016 order items, $3.6M in synthetic sales
- Charts generated: 4 visualizations in reports/ directory

**Follow-up questions you should be ready for:**
- "Why synthetic data?" → "Reproducibility, controlled data-quality issues, no privacy concerns, educational purpose"
- "Why MySQL?" → "Open-source, robust, widely used in industry, good for learning relational design"
- "Why this dataset size?" → "Enough records for meaningful aggregation while remaining manageable"

---

### 2. "What SQL concepts did you implement?"

**Be specific about what's in your `sql/` directory:**

**Table Design:**
- PRIMARY KEY on every table
- FOREIGN KEY constraints: orders→customers, order_items→orders, order_items→products, customers→regions
- INDEXES on foreign keys and frequently filtered columns
- ENGINE=InnoDB for transaction support

**Joins demonstrated:**
```sql
-- Inner join: orders with customers
SELECT o.order_id, c.name, o.total_amount
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id;

-- Left join: all orders even if customer data missing
SELECT o.order_id, c.name, o.total_amount
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id;
```

**Aggregation:**
```sql
-- Total sales by category
SELECT p.category, SUM(oi.total_price) as total_sales
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.status = 'completed'
GROUP BY p.category
ORDER BY total_sales DESC;
```

**Subqueries:**
```sql
-- Customers who spent above average
SELECT c.name, SUM(o.total_amount) as total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.status = 'completed'
GROUP BY c.customer_id
HAVING total_spent > (SELECT AVG(total_spent) 
                      FROM (SELECT SUM(total_amount) as total_spent
                            FROM orders WHERE status = 'completed')
                      AS avg_spend);
```

**CTEs:**
```sql
WITH customer_spending AS (
    SELECT c.customer_id, c.name, SUM(o.total_amount) as total_spent,
           COUNT(o.order_id) as order_count
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.status = 'completed'
    GROUP BY c.customer_id
),
ranked_customers AS (
    SELECT customer_id, name, total_spent, order_count,
           RANK() OVER (ORDER BY total_spent DESC) as spend_rank
    FROM customer_spending
)
SELECT * FROM ranked_customers WHERE spend_rank <= 10;
```

**CASE statements:**
```sql
-- Price tier classification
SELECT product_id, name, price,
       CASE 
           WHEN price < 50 THEN 'Budget'
           WHEN price < 150 THEN 'Mid-range'
           ELSE 'Premium'
       END as price_tier
FROM products;

-- Order status categorization
SELECT order_id, total_amount,
       CASE status
           WHEN 'completed' THEN 'Successful'
           WHEN 'cancelled' THEN 'Cancelled'
           WHEN 'returned' THEN 'Returned'
           ELSE 'Unknown'
       END as status_category
FROM orders;
```

**Window functions:**
```sql
-- Top 3 products by sales per category
SELECT product_id, category, total_price,
       RANK() OVER (PARTITION BY category ORDER BY total_price DESC) as category_rank
FROM (
    SELECT p.product_id, p.category, SUM(oi.total_price) as total_price
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    JOIN orders o ON oi.order_id = o.order_id
    WHERE o.status = 'completed'
    GROUP BY p.product_id
) subq
WHERE category_rank <= 3;
```

---

### 3. "How did you clean and validate the data?"

**Talking points:**
- Referential integrity: Verified all orders have valid customer references
- Data type consistency: Ensured numeric fields are proper types, dates are in YYYY-MM-DD format
- No orphaned records: Checked order_items reference valid orders and products
- Random seed: Used seed=42 for reproducibility
- Controlled data-quality issues: 5% of orders marked as "cancelled" status
- CSV validation: Loaded data with Pandas, checked for missing values, inconsistent formats

**Specific validation queries/Code:**
```python
# Check for orphaned orders (customers that don't exist)
orphan_orders = full_data.merge(customers[['customer_id']], on='customer_id', how='left') \
    .filter(customer_id_y.isnull()).shape[0]

# Check for missing values
print(full_data.isnull().sum())

# Validate total_price = quantity * unit_price
valid_items = full_data[abs(full_data['total_price'] - (full_data['quantity'] * full_data['unit_price'])) < 0.01]
```

---

### 4. "Show me a Python analysis you're proud of."

**Points to demonstrate:**
- Reusable `get_db_connection()` function with environment variables
- Data merging across multiple DataFrames (6 tables joined)
- Matplotlib chart generation and saving to files
- NumPy statistical analysis (mean, median, std dev)
- Conditional analysis with CASE-like logic

**Key code snippet:**
```python
# Merge 5 datasets into one analysis view
full = order_items.merge(products[['product_id','category','price']], on='product_id') \
    .merge(orders[['order_id','customer_id','total_amount','status']], on='order_id') \
    .merge(customers[['customer_id','name','region_id']], on='customer_id') \
    .merge(regions[['region_id','region_name']], on='region_id')

# Aggregation with filtering
category_sales = (
    full[full['status'] == 'completed']
    .groupby('category')['total_price']
    .sum()
    .sort_values(ascending=False)
)

# NumPy statistical analysis
prices = products['price'].values
print(f"Mean: ${np.mean(prices):.2f}")
print(f"Median: ${np.median(prices):.2f}")
print(f"Std Dev: ${np.std(prices):.2f}")
```

---

### 5. "What business insights did you find?"

**Key insights from the synthetic data:**

| Insight | Detail |
|---------|--------|
| **Revenue by category** | Automotive leads at $899,932.17, but represents a niche category. More balanced distribution would be typical for broad retail. |
| **Revenue by region** | Central region performs best at $802,170.61, North lowest at $641,818.91. Target underperforming regions (North, South). |
| **Customer segmentation** | Top customer (Kate Thomas) spends $301,563.86 — nearly 2x the 10th place customer. Indicates loyalty program opportunity. |
| **Product pricing** | Mean $109.07, median $97.59 — slight right-skew, many affordable items with premium outliers (Automotive up to $318.02). |
| **Order patterns** | 95% of orders are completed, 5% cancelled. Average 3.01 items per order. |
| **Sales distribution** | Central region exceeds its sales target proportionally most strongly based on the synthetic targets. |

**Questions to prepare for:**
- "Which region would you prioritize for marketing?" → Central (best performance) or North (lowest performance, growth opportunity)
- "How would you identify high-value customers?" → RFM analysis (Recency, Frequency, Monetary), top 10% by total spend
- "What would you do with real customer data that you can't do with synthetic?" → Privacy preservation, GDPR/CCPA compliance, real marketing spend ROI

---

### 6. "What would you improve if you had more time?"

**Strong answering points:**
- "Connect to a production MySQL database with real customer data"
- "Implement more sophisticated segmentation (RFM, clustering)"
- "Add time-series forecasting for sales prediction"
- "Build an interactive dashboard with Plotly or Streamlit"
- "Implement data pipeline for incremental data updates"
- "Add more data-quality scenarios (missing values, outliers, data type coercion)"
- "Include PostgreSQL features for comparison (JSONB, full-text search)"
- "Containerize with Docker for reproducible deployment"

---

### 7. Technical SQL Quiz — Be Ready To Write On the Whiteboard

**Practice these:**

```sql
-- 1. Find total sales per category for completed orders only
SELECT p.category, SUM(oi.total_price) as total_sales
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.status = 'completed'
GROUP BY p.category;

-- 2. Find the top 3 customers by total lifetime spend
SELECT c.name, SUM(o.total_amount) as lifetime_spend
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.status = 'completed'
GROUP BY c.customer_id
ORDER BY lifetime_spend DESC
LIMIT 3;

-- 3. Calculate running total of sales by order date
SELECT order_date, total_amount,
       SUM(total_amount) OVER (ORDER BY order_date) as running_total
FROM orders
WHERE status = 'completed'
ORDER BY order_date;

-- 4. Find products that have never been ordered
SELECT p.product_id, p.name
FROM products p
LEFT JOIN order_items oi ON p.product_id = oi.product_id
WHERE oi.item_id IS NULL;

-- 5. Find the month with highest total sales
SELECT DATE_FORMAT(order_date, '%Y-%m') as sales_month,
       SUM(total_amount) as monthly_sales
FROM orders
WHERE status = 'completed'
GROUP BY sales_month
ORDER BY monthly_sales DESC
LIMIT 1;
```

---

### 8. Behavioral Questions

**STAR method examples from this project:**
- **Situation:** "I needed to build a complete analytics portfolio project from scratch"
- **Task:** "Design and implement all six phases: data generation, MySQL, Python analysis, testing, documentation, and GitHub publication"
- **Action:** "Used Python with fixed seed 42 for reproducibility, created proper relational schema with foreign keys, wrote beginner-to-advanced SQL queries including CTEs and window functions, generated Matplotlib charts, documented everything in markdown"
- **Result:** "Created a professional GitHub-ready project with 500 customers, 100 products, 2000 orders, analytical insights, and 4 data visualizations — all using synthetic data for controlled, educational purposes"

**Question: "Tell me about a challenge you faced and how you resolved it."**
- *Answer could cover:* MySQL user permission issues, Python package installation, CSV column mismatches, chart generation challenges, and how each was resolved through persistent troubleshooting and documentation.

---

## Quick Reference Cheat Sheet

### Key Commands
```bash
# Generate data
python generate_data.py

# Run analysis (CSV mode - no MySQL needed)
python analyze_data.py

# Run analysis (with MySQL credentials)
MYSQL_USER=retail_user MYSQL_PASSWORD=Retail2024! python analyze_data.py

# Start MySQL server
python start_mysql.py

# Install dependencies
python -m pip install pandas numpy matplotlib mysql-connector-python
```

### Key Formulas
- Total Sales = Σ(order_items.total_price)
- Average Order Value = Total Sales / Completed Orders
- Customer Lifetime Value = Σ(all orders for customer)
- Price Tier: <$50=Budget, $50-$150=Mid-range, >$150=Premium

### Key Metrics (from this project)
- Total Sales: $3,624,603.55
- Completed Orders: 1,900 (95%)
- Cancelled Orders: 100 (5%)
- Total Order Items: 6,016
- Average Items per Order: 3.01
- Top Customer: Kate Thomas ($301,563.86)
- Mean Product Price: $109.07
- Median Product Price: $97.59