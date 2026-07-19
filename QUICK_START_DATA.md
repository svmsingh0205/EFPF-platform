# ⚡ Quick Start - Generate Your Data in 5 Minutes!

## 🚀 Three Simple Steps

### Step 1: Install Required Packages (2 minutes)

```bash
pip install pandas numpy faker pyarrow
```

That's it! Just 4 packages needed.

---

### Step 2: Run the Generator (3 minutes)

```bash
python generate_sample_data.py
```

**That's all!** Sit back and watch as 15 enterprise data sources are generated.

---

### Step 3: Verify Your Data (30 seconds)

```bash
# Windows
dir data\bronze\

# Mac/Linux
ls -la data/bronze/
```

You should see 15 folders with data files!

---

## ✅ What You Just Created

### 15 Enterprise Data Sources

| # | Source | Format | Records | Size |
|---|--------|--------|---------|------|
| 1 | Employee Transactions | CSV | 100K | ~15 MB |
| 2 | Budget Actuals | Parquet | 100K | ~8 MB |
| 3 | Planning Submissions | JSON | 10K | ~25 MB |
| 4 | Employee Master | CSV | 5K | ~2 MB |
| 5 | Vendor Master | XML | 1K | ~1 MB |
| 6 | Projects | JSON | 2.5K | ~1 MB |
| 7 | Applications | CSV | 850 | <1 MB |
| 8 | Assets | Parquet | 45K | ~3 MB |
| 9 | Departments | CSV | 850 | <1 MB |
| 10 | Products | JSON | 3.2K | <1 MB |
| 11 | Value Streams | CSV | 180 | <1 MB |
| 12 | Cost Centers | CSV | 2.4K | <1 MB |
| 13 | Internal Orders | CSV | 9.8K | ~1 MB |
| 14 | Exchange Rates | JSON | 5K | <1 MB |
| 15 | Geography | CSV | 5.6K | <1 MB |

**Total:** ~60 MB of realistic enterprise data!

---

## 🎯 Quick Examples

### Read Employee Data

```python
import pandas as pd

# Read employee transactions
df = pd.read_csv('data/bronze/employee_transactions/emp_trans_20260618.csv')
print(df.head())
print(f"Total records: {len(df):,}")
```

### Read Actuals Data (Parquet)

```python
import pandas as pd

# Read budget actuals
df = pd.read_parquet('data/bronze/actuals_history/actuals_202606.parquet')
print(df.head())
```

### Read Planning Data (JSON)

```python
import json

# Read planning submissions
with open('data/bronze/planning_submissions/submissions_10000.json', 'r') as f:
    data = json.load(f)

print(f"Total submissions: {len(data)}")
print(data[0])  # First submission
```

---

## 🔧 Options

### Small Dataset (Fast - 30 seconds)

```bash
python generate_sample_data.py --small
```

- 1,000 transactions
- 500 employees
- Perfect for testing

### Medium Dataset (Default - 3 minutes)

```bash
python generate_sample_data.py --medium
```

- 100,000 transactions
- 5,000 employees
- Good for development

### Large Dataset (30 minutes)

```bash
python generate_sample_data.py --large
```

- 1,000,000 transactions
- 50,000 employees
- Production-scale testing

---

## 📊 Sample Data Preview

### Employee Transactions CSV
```
TransactionID,EmployeeID,DepartmentID,Amount,Currency
1,12345,42,1234.56,USD
2,23456,58,2500.00,EUR
3,34567,103,890.25,GBP
```

### Budget Actuals Parquet
```
FiscalYear | Department | Amount    | Budget    | Variance
2025       | Finance    | 125000.00 | 120000.00 | -5000.00
2025       | IT         | 450000.00 | 500000.00 | 50000.00
```

### Planning Submissions JSON
```json
{
  "submissionId": "abc-123",
  "planVersion": "PV1",
  "fiscalYear": 2026,
  "targetAmount": 500000.00,
  "plannedAmount": 485000.00
}
```

---

## ✨ Features

### Realistic Data
- ✅ Proper dates (last 2-5 years)
- ✅ Valid currencies (USD, EUR, GBP)
- ✅ Correct foreign key relationships
- ✅ Enterprise-realistic distributions

### Multiple Formats
- ✅ CSV (7 sources)
- ✅ JSON (5 sources)
- ✅ Parquet (2 sources)
- ✅ XML (1 source)

### Ready to Use
- ✅ Load directly into SQL Server
- ✅ Process with pandas/PySpark
- ✅ Analyze with Power BI
- ✅ Practice data engineering

---

## 🎓 What to Do Next

### 1. Explore the Data

```python
import pandas as pd

# Employee Transactions
df = pd.read_csv('data/bronze/employee_transactions/emp_trans_20260618.csv')
print(df.describe())
print(df.info())

# Top spending departments
print(df.groupby('DepartmentID')['Amount'].sum().sort_values(ascending=False).head(10))
```

### 2. Load to SQL Server

```python
import pyodbc
import pandas as pd

# Connect to SQL Server
conn = pyodbc.connect(
    'Driver={ODBC Driver 17 for SQL Server};'
    'Server=localhost;'
    'Database=EFPF;'
    'Trusted_Connection=yes;'
)

# Load employee transactions
df = pd.read_csv('data/bronze/employee_transactions/emp_trans_20260618.csv')
df.to_sql('EmployeeTransactions', conn, if_exists='replace', index=False)

print("✅ Data loaded to SQL Server!")
```

### 3. Create Your First Analysis

```python
import pandas as pd
import matplotlib.pyplot as plt

# Read data
df = pd.read_csv('data/bronze/employee_transactions/emp_trans_20260618.csv')

# Spending by type
spending = df.groupby('TransactionType')['Amount'].sum()

# Plot
spending.plot(kind='bar')
plt.title('Spending by Transaction Type')
plt.ylabel('Amount (USD)')
plt.show()
```

### 4. Start Building Pipelines

- Bronze → Silver (cleansing)
- Silver → Gold (dimensional model)
- Gold → Power BI (analytics)

---

## 🆘 Common Issues

### "Module not found"

```bash
pip install pandas numpy faker pyarrow
```

### "Permission denied"

```bash
# Create data directory manually
mkdir -p data/bronze

# Or use administrator/sudo
```

### "Out of memory"

```bash
# Use smaller dataset
python generate_sample_data.py --small
```

---

## 📚 Learn More

- **Complete Guide:** `DATA_GENERATION_GUIDE.md`
- **Data Catalog:** `docs/DATA_CATALOG.md`
- **Project Setup:** `docs/GET_STARTED.md`

---

## 🎉 Success!

You now have 15 enterprise data sources ready to use!

**Total Time:** < 5 minutes  
**Total Data:** ~60 MB  
**Total Files:** 15 sources  
**Ready for:** SQL Server, Python, Power BI, PySpark  

---

**🚀 Happy Building!**

*EFPF Platform - Enterprise Data Engineering Project*  
*Version 1.0.0 | June 18, 2026*
