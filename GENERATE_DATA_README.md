# 🚀 Quick Start: Generate 100M Rows in 3 Steps

## ⚡ Super Fast Start

### Step 1: Install Dependencies (30 seconds)
```bash
pip install pandas numpy faker pyarrow openpyxl tqdm
```

### Step 2: Run Generator (45-90 minutes)
```bash
python generate_100m_rows.py
```

### Step 3: Verify (30 seconds)
```bash
dir data\bronze\*.*
```

**That's it!** You now have 91 million rows of enterprise financial data!

---

## 📊 What You Get

### 8 Different Data Formats

| Format | Files | Rows | Size | Description |
|--------|-------|------|------|-------------|
| 📄 **CSV** | 20 | 20M | 3-4 GB | Employee transactions |
| 📦 **Parquet** | 30 | 30M | 2-3 GB | Budget actuals (optimized) |
| 📋 **JSON** | 15 | 15M | 2-3 GB | Planning submissions |
| 📊 **Excel** | 10 | 5M | 1-2 GB | Vendor invoices |
| 🗂️ **XML** | 5 | 1M | 500 MB | Project budgets |
| 📧 **Text** | 10 | 1M | 300 MB | Email requests (unstructured) |
| 🔍 **JSON** | 15 | 15M | 2-3 GB | Audit logs |
| 📈 **Excel** | 8 | 4M | 1 GB | Forecast models |

**Total:** 113 files | 91 million rows | 8-15 GB

---

## 🎯 Generated Data Structure

```
data/
└── bronze/
    ├── employee_transactions_csv/
    │   ├── emp_trans_part_001.csv (1M rows)
    │   ├── emp_trans_part_002.csv (1M rows)
    │   └── ... (20 files)
    │
    ├── actuals_history_parquet/
    │   ├── actuals_part_001.parquet (1M rows)
    │   ├── actuals_part_002.parquet (1M rows)
    │   └── ... (30 files)
    │
    ├── planning_submissions_json/
    │   ├── planning_part_001.json (1M rows)
    │   └── ... (15 files)
    │
    ├── vendor_invoices_excel/
    │   ├── vendor_invoices_part_001.xlsx (500K rows)
    │   └── ... (10 files)
    │
    ├── project_budgets_xml/
    │   ├── project_budgets_part_001.xml (200K rows)
    │   └── ... (5 files)
    │
    ├── email_requests_unstructured/
    │   ├── email_requests_part_001.txt (100K emails)
    │   └── ... (10 files)
    │
    ├── audit_logs_json/
    │   ├── audit_logs_part_001.json (1M rows)
    │   └── ... (15 files)
    │
    └── forecast_models_excel/
        ├── forecast_models_part_001.xlsx (500K rows)
        └── ... (8 files)
```

---

## 🔍 Sample Data Preview

### CSV - Employee Transactions
```csv
TransactionID,EmployeeID,DepartmentID,Department,Amount,Currency,Status
1,2345,15,Finance,12543.67,USD,Approved
2,3456,22,IT,8902.34,EUR,Submitted
3,4567,8,Sales,45678.90,GBP,Posted
```

### JSON - Planning Submissions
```json
{
  "submissionId": "abc-123-def",
  "planVersion": "PV1",
  "fiscalYear": 2026,
  "amounts": {
    "target": 500000.00,
    "planned": 485000.00,
    "forecast": 492000.00,
    "currency": "USD"
  },
  "workflow": {
    "status": "Approved",
    "submittedBy": "john.doe@company.com"
  }
}
```

### Parquet - Budget Actuals
```
FiscalYear | Department | BudgetAmount | ActualAmount | Variance
2025       | Finance    | 120000.00    | 125000.00    | -5000.00
2025       | IT         | 500000.00    | 450000.00    | 50000.00
```

### Excel - Vendor Invoices
```
InvoiceID    VendorName           InvoiceAmount  PaymentStatus  Currency
INV-445521   Acme Corp            $45,230.50     Paid           USD
INV-223456   Global Services      €32,100.00     Pending        EUR
```

### XML - Project Budgets
```xml
<Project>
  <ProjectID>proj-12345</ProjectID>
  <ProjectName>Cloud Migration</ProjectName>
  <Budget>
    <Total currency="USD">2500000.00</Total>
    <Spent>1250000.00</Spent>
    <Remaining>1250000.00</Remaining>
  </Budget>
  <Status>Active</Status>
</Project>
```

### Text - Unstructured Email Requests
```
Hi Team,

I need budget approval for $125,000 USD for Digital Transformation 
Initiative. This is for IT department.

Project details:
- Start date: 2025-03-15
- Expected completion: 2026-02-28
- Justification: Infrastructure upgrade to support cloud migration...

Please approve at your earliest convenience.

Best regards,
John Smith
```

---

## 📈 Generation Progress

You'll see:

```
================================================================================
🚀 EFPF Platform - 100M Row Data Generator
================================================================================

This will generate ~90M+ rows across multiple formats:
  • CSV, Parquet, JSON, Excel, XML, Unstructured Text

Estimated time: 45-90 minutes
Estimated size: 8-15 GB
================================================================================

✓ Created directory structure

📄 Generating Employee Transactions (CSV) - 20M rows...
CSV Files: 100%|████████████████████| 20/20 [25:30<00:00, 76.50s/file]

📦 Generating Budget Actuals (Parquet) - 30M rows...
Parquet Files: 100%|████████████████| 30/30 [20:15<00:00, 40.50s/file]

📋 Generating Planning Submissions (JSON) - 15M rows...
JSON Files: 100%|█████████████████| 15/15 [18:45<00:00, 75.00s/file]

📊 Generating Vendor Invoices (Excel) - 5M rows...
Excel Files: 100%|████████████████| 10/10 [12:30<00:00, 75.00s/file]

🗂️ Generating Project Budgets (XML) - 1M rows...
XML Files: 100%|██████████████████| 5/5 [03:20<00:00, 40.00s/file]

📧 Generating Email Requests (Unstructured) - 1M rows...
Email Files: 100%|████████████████| 10/10 [02:15<00:00, 13.50s/file]

🔍 Generating Audit Logs (Nested JSON) - 15M rows...
Audit JSON Files: 100%|██████████| 15/15 [16:40<00:00, 66.67s/file]

📈 Generating Forecast Models (Excel) - 4M rows...
Forecast Excel Files: 100%|██████| 8/8 [10:20<00:00, 77.50s/file]

================================================================================
📊 GENERATION COMPLETE!
================================================================================

✅ Total Files Generated: 113
✅ Total Data Size: 12.34 GB
✅ Output Directory: data/bronze

📁 Breakdown by Format:
   - CSV (Employee Transactions): 20M rows
   - Parquet (Budget Actuals): 30M rows
   - JSON (Planning Submissions): 15M rows
   - Excel (Vendor Invoices): 5M rows
   - XML (Project Budgets): 1M rows
   - Unstructured Text (Email Requests): 1M rows
   - JSON (Audit Logs): 15M rows
   - Excel (Forecast Models): 4M rows

   🎯 TOTAL: 91 MILLION ROWS

================================================================================

⏱️  Time Elapsed: 1:49:35
⚡ Average Speed: 13,802 rows/second

✨ Data generation complete! Ready for ingestion.
================================================================================
```

---

## 💡 What to Do with This Data

### 1. Load to SQL Server

```python
import pandas as pd
import pyodbc

# Connect to SQL Server
conn = pyodbc.connect(
    'Driver={ODBC Driver 17 for SQL Server};'
    'Server=localhost;'
    'Database=EFPF;'
    'Trusted_Connection=yes;'
)

# Load CSV
df = pd.read_csv('data/bronze/employee_transactions_csv/emp_trans_part_001.csv')
df.to_sql('EmployeeTransactions', conn, if_exists='append', index=False)

# Load Parquet
df = pd.read_parquet('data/bronze/actuals_history_parquet/actuals_part_001.parquet')
df.to_sql('BudgetActuals', conn, if_exists='append', index=False)

print("✅ Data loaded to SQL Server!")
```

### 2. Analyze with Pandas

```python
import pandas as pd

# Read data
df = pd.read_csv('data/bronze/employee_transactions_csv/emp_trans_part_001.csv')

# Basic statistics
print(df.describe())
print(f"\nTotal Transactions: {len(df):,}")
print(f"Total Amount: ${df['Amount'].sum():,.2f}")

# Top departments by spending
top_depts = df.groupby('Department')['Amount'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Departments by Spending:")
print(top_depts)
```

### 3. Process with PySpark

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("EFPF").getOrCreate()

# Read Parquet (fast!)
df = spark.read.parquet('data/bronze/actuals_history_parquet/actuals_part_*.parquet')

# Aggregate
summary = df.groupBy('Department', 'FiscalYear').agg(
    {'BudgetAmount': 'sum', 'ActualAmount': 'sum'}
)

summary.show()
```

### 4. Load to Power BI

1. Open Power BI Desktop
2. Get Data → Folder
3. Point to `data/bronze/actuals_history_parquet/`
4. Combine files
5. Load data
6. Create visualizations

### 5. Parse Unstructured Text

```python
import re

# Read email requests
with open('data/bronze/email_requests_unstructured/email_requests_part_001.txt', 'r') as f:
    emails = f.read().split('=' * 80)

# Extract amounts using regex
amounts = []
for email in emails:
    match = re.search(r'\$?([\d,]+(?:\.\d{2})?)\s*(USD|EUR|GBP)', email)
    if match:
        amount = float(match.group(1).replace(',', ''))
        currency = match.group(2)
        amounts.append((amount, currency))

print(f"Extracted {len(amounts)} budget requests from unstructured emails")
```

---

## 🎓 Learning Scenarios

### Scenario 1: Multi-Format ETL Pipeline
**Task:** Build a pipeline that ingests all 8 formats into a unified SQL Server database.

**Skills:** 
- CSV bulk loading
- Parquet reading
- JSON parsing
- Excel extraction
- XML parsing
- Text mining
- Schema normalization

### Scenario 2: Data Quality Checks
**Task:** Validate data quality across all sources.

**Checks:**
- ✓ Referential integrity (all DepartmentIDs exist)
- ✓ Amount calculations (Quantity × Rate = Amount)
- ✓ Date consistency (EndDate > StartDate)
- ✓ No duplicates on composite keys
- ✓ Currency code validation

### Scenario 3: Performance Optimization
**Task:** Optimize query performance on 30M+ row actuals table.

**Techniques:**
- Indexing strategies
- Table partitioning (by FiscalYear)
- Columnstore indexes
- Query plan analysis
- Statistics updates

### Scenario 4: Unstructured Data Processing
**Task:** Extract structured data from email requests using NLP.

**Approach:**
- Named entity recognition
- Amount extraction with regex
- Date parsing
- Department classification
- Sentiment analysis

### Scenario 5: Real-Time Analytics
**Task:** Build streaming analytics on audit logs.

**Components:**
- Stream processing (Kafka/Event Hub)
- Real-time aggregation
- Anomaly detection
- Alert generation
- Dashboard updates

---

## 🔧 Customization

### Change Row Counts

Edit `generate_100m_rows.py`:

```python
# Generate more or fewer rows
generate_employee_transactions_csv(num_files=40)  # 40M rows instead of 20M
generate_actuals_history_parquet(num_files=50)    # 50M rows instead of 30M
```

### Change Output Directory

```python
OUTPUT_DIR = "path/to/your/directory"
```

### Add Custom Departments

```python
DEPARTMENTS = [
    "Your Dept 1",
    "Your Dept 2",
    # ... add more
]
```

### Adjust Amount Ranges

```python
# Smaller amounts
'Amount': np.round(np.random.lognormal(6, 1.5, CHUNK_SIZE), 2)  # $100-$10K range

# Larger amounts
'Amount': np.round(np.random.lognormal(10, 2, CHUNK_SIZE), 2)  # $10K-$500K range
```

---

## 🆘 Troubleshooting

### Error: "No module named 'pandas'"
```bash
pip install pandas numpy faker pyarrow openpyxl tqdm
```

### Error: "Permission denied"
- Close Excel/any programs using the data directory
- Run as administrator
- Change OUTPUT_DIR to a different location

### Error: "Out of memory"
- Reduce CHUNK_SIZE from 100000 to 50000
- Close other applications
- Reduce num_files parameters

### Error: "Disk full"
- Need 15+ GB free space
- Change OUTPUT_DIR to drive with more space
- Generate fewer files

### Generation is very slow
- Use SSD instead of HDD
- Close antivirus temporarily
- Reduce num_files to generate less data

---

## 📊 Performance Benchmarks

| Machine | Time | Speed |
|---------|------|-------|
| Modern Laptop (i7, 16GB RAM, SSD) | 45-60 min | 20-25K rows/sec |
| Desktop (i9, 32GB RAM, NVMe) | 30-45 min | 30-40K rows/sec |
| Older Laptop (i5, 8GB RAM, HDD) | 90-120 min | 10-15K rows/sec |

---

## ✅ Verification Checklist

After generation:

- [ ] Check total file count: Should be 113 files
- [ ] Check total size: Should be 8-15 GB
- [ ] Verify CSV files open correctly
- [ ] Verify Parquet files readable
- [ ] Verify JSON files valid
- [ ] Verify Excel files open
- [ ] Verify XML files well-formed
- [ ] Run sample queries on data
- [ ] Load subset to SQL Server
- [ ] Profile data distributions

---

## 🎉 Success!

You now have:

✅ 91 million rows of realistic financial data  
✅ 8 different data formats (CSV, Parquet, JSON, Excel, XML, Text)  
✅ Multiple use cases (ETL, analytics, ML, data quality)  
✅ Enterprise-scale testing environment  
✅ Portfolio-worthy data engineering project  

---

## 📚 Next Steps

1. **Load to Database:** Use SQL Server BULK INSERT or Python
2. **Build ETL Pipeline:** Bronze → Silver → Gold
3. **Create Dashboards:** Power BI or Tableau
4. **Run Analytics:** Python, PySpark, or SQL
5. **Train ML Models:** Forecasting, anomaly detection
6. **Document Project:** Add to resume and GitHub

---

## 📞 Need Help?

- **Check:** `DATA_CONFIG.md` for detailed schema info
- **Review:** Script comments for customization
- **Search:** Stack Overflow for specific errors
- **Ask:** Data engineering communities on Reddit

---

**🚀 Happy Data Engineering!**

*EFPF Platform - Enterprise Financial Planning & Forecasting*  
*Version 1.0.0 | June 18, 2026*
