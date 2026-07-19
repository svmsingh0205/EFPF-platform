# ⚡ Generate 100 Million Rows - Super Quick Start

## 🎯 3 Steps to 91 Million Rows

### Step 1: Install (30 seconds)
```bash
pip install pandas numpy faker pyarrow openpyxl tqdm
```

### Step 2: Generate (45-90 minutes)
```bash
python generate_100m_rows.py
```

### Step 3: Verify (1 minute)
```bash
python verify_generated_data.py
```

**Done! 🎉**

---

## 📊 What You Get

- **20M rows** - Employee Transactions (CSV)
- **30M rows** - Budget Actuals (Parquet)
- **15M rows** - Planning Submissions (JSON)
- **5M rows** - Vendor Invoices (Excel)
- **1M rows** - Project Budgets (XML)
- **1M rows** - Email Requests (Unstructured Text)
- **15M rows** - Audit Logs (JSON)
- **4M rows** - Forecast Models (Excel)

**Total: 91 Million Rows | 113 Files | 8-15 GB**

---

## 🚀 Progress Bar Example

```
================================================================================
🚀 EFPF Platform - 100M Row Data Generator
================================================================================

✓ Created directory structure

📄 Generating Employee Transactions (CSV) - 20M rows...
CSV Files: 100%|████████████████████| 20/20 [25:30<00:00]

📦 Generating Budget Actuals (Parquet) - 30M rows...
Parquet Files: 100%|████████████████| 30/30 [20:15<00:00]

... (continues for all 8 formats)

✅ Total Files Generated: 113
✅ Total Data Size: 12.34 GB
✅ TOTAL: 91 MILLION ROWS

⏱️  Time Elapsed: 1:05:23
⚡ Average Speed: 23,147 rows/second

✨ Data generation complete! Ready for ingestion.
================================================================================
```

---

## 📁 Output Structure

```
data/bronze/
├── employee_transactions_csv/        (20 files, 20M rows)
├── actuals_history_parquet/          (30 files, 30M rows)
├── planning_submissions_json/        (15 files, 15M rows)
├── vendor_invoices_excel/            (10 files, 5M rows)
├── project_budgets_xml/              (5 files, 1M rows)
├── email_requests_unstructured/      (10 files, 1M rows)
├── audit_logs_json/                  (15 files, 15M rows)
└── forecast_models_excel/            (8 files, 4M rows)
```

---

## 🔍 Quick Checks

### Check files were created:
```bash
# Windows
dir /s data\bronze

# See file count
dir data\bronze\employee_transactions_csv\*.csv
```

### Load sample data:
```python
import pandas as pd

# CSV
df = pd.read_csv('data/bronze/employee_transactions_csv/emp_trans_part_001.csv')
print(f"CSV rows: {len(df):,}")
print(df.head())

# Parquet
df = pd.read_parquet('data/bronze/actuals_history_parquet/actuals_part_001.parquet')
print(f"Parquet rows: {len(df):,}")
print(df.head())

# JSON
import json
with open('data/bronze/planning_submissions_json/planning_part_001.json') as f:
    data = json.load(f)
print(f"JSON records: {len(data):,}")
print(data[0])
```

---

## 💡 What's Different from Other Generators?

### This generator creates:

✅ **Multiple Formats** - CSV, Parquet, JSON, Excel, XML, Text (not just CSV)  
✅ **Realistic Data** - Log-normal distributions, proper variance, business logic  
✅ **Referential Integrity** - All foreign keys are valid  
✅ **Unstructured Data** - Email requests for NLP/text mining  
✅ **Nested JSON** - Complex hierarchical structures  
✅ **Excel Multi-sheet** - Realistic business user files  
✅ **Audit Trails** - Complete change history tracking  
✅ **Calculated Fields** - Formulas and computed values  

---

## 🎯 Use Cases

### 1. ETL Pipeline Testing
Load all 8 formats into SQL Server → Test multi-format ingestion

### 2. Big Data Processing
Use Parquet files with PySpark → 30M row analytics

### 3. Data Quality Validation
Implement referential integrity checks → Business rule validation

### 4. BI Dashboard Performance
Load to Power BI → Test dashboard with large datasets

### 5. NLP/Text Mining
Process unstructured email requests → Extract structured data

### 6. ML Model Training
Use forecast models and actuals → Build prediction models

---

## 🆘 Common Issues

### "ModuleNotFoundError"
```bash
pip install pandas numpy faker pyarrow openpyxl tqdm
```

### "No space left on device"
- Need 15+ GB free
- Change OUTPUT_DIR in script

### "Out of memory"
- Reduce CHUNK_SIZE from 100000 to 50000
- Close other apps

### Very slow generation
- Use SSD (5-10x faster than HDD)
- Disable antivirus temporarily

---

## 📚 Full Documentation

For complete details, see:
- **`DATA_GENERATION_COMPLETE.md`** - Complete guide
- **`DATA_CONFIG.md`** - Schema reference
- **`GENERATE_DATA_README.md`** - Detailed instructions

---

## ⏱️ Expected Time

| Machine | Time |
|---------|------|
| High-end (i9, 32GB, NVMe) | 30-45 min |
| Mid-range (i7, 16GB, SSD) | 45-60 min |
| Budget (i5, 8GB, HDD) | 90-120 min |

---

## ✅ Success Criteria

After running, you should have:
- [ ] 113 total files
- [ ] 8-15 GB total size
- [ ] All 8 directories present
- [ ] Verification script passes all checks
- [ ] Sample files open correctly
- [ ] No error messages in output

---

## 🎉 You're Ready!

Just run:
```bash
python generate_100m_rows.py
```

Then verify:
```bash
python verify_generated_data.py
```

**That's it! Enjoy your 91 million rows! 🚀**

---

*EFPF Platform | June 18, 2026 | v1.0.0*
