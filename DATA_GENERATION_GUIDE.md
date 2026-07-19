# 📊 EFPF Data Generation Guide

## Quick Start - Generate All 15 Data Sources

### Step 1: Install Dependencies

```bash
# Install required Python packages
pip install pandas numpy faker pyarrow

# Or install all requirements
pip install -r requirements.txt
```

### Step 2: Generate Data

```bash
# Quick test (small dataset - fast!)
python generate_sample_data.py --small

# Medium dataset (default - recommended)
python generate_sample_data.py --medium

# Large dataset (takes time!)
python generate_sample_data.py --large
```

### Step 3: Verify Data

```bash
# Check generated files
ls -R data/bronze/

# On Windows:
dir data\bronze\ /s
```

---

## 📦 What Gets Generated

### Dataset Sizes

| Size | Transactions | Actuals | Employees | Total Files | Est. Time |
|------|--------------|---------|-----------|-------------|-----------|
| Small | 1K | 1K | 500 | 15 | ~30 sec |
| Medium | 100K | 100K | 5K | 15 | ~5 min |
| Large | 1M | 1M | 50K | 15 | ~30 min |

### 15 Data Sources Generated

**🔴 Large Data (Millions of transactions)**
1. **Employee Transactions** - SAP ERP data (CSV)
   - Financial transactions, expenses, time tracking
   - 50 columns with amounts, currencies, GL accounts

2. **Budget Actuals History** - Oracle Financials (Parquet)
   - 5 years of historical actuals
   - 50 columns with budget, variance, forecasts

3. **Planning Submissions** - Anaplan data (JSON)
   - Planning submissions with approval chains
   - Nested JSON structure with line items

**🟡 Medium Data (Thousands of records)**
4. **Employee Master** - Workday HR data (CSV)
   - Employee demographics, salary, department
   - 35 columns

5. **Vendor Master** - Ariba procurement (XML)
   - Vendor details, contacts, credit limits
   - XML structure

6. **Project Portfolio** - MS Project data (JSON)
   - Project details, budgets, status

7. **Application Inventory** - ServiceNow CMDB (CSV)
   - Application catalog with ownership

8. **Asset Register** - Asset management (Parquet)
   - Fixed assets with purchase history

**🟢 Small Data (Reference data)**
9. **Department Hierarchy** - Org structure (CSV)
10. **Product Catalog** - Product master (JSON)
11. **Value Stream Mapping** - Strategic planning (CSV)
12. **Cost Center Master** - SAP FI/CO (CSV)
13. **Internal Order Master** - SAP CO (CSV)
14. **Currency Exchange Rates** - Bloomberg (JSON)
15. **Geography Master** - MDM reference (CSV)

---

## 📁 Output Directory Structure

```
data/
└── bronze/
    ├── employee_transactions/
    │   └── emp_trans_20260618.csv
    ├── actuals_history/
    │   └── actuals_202606.parquet
    ├── planning_submissions/
    │   └── submissions_*.json
    ├── hr_employee/
    │   └── employees_20260618.csv
    ├── vendor_master/
    │   └── vendors_20260615.xml
    ├── project_portfolio/
    │   └── projects_20260618.json
    ├── application_inventory/
    │   └── applications_20260615.csv
    ├── asset_register/
    │   └── assets_202606.parquet
    ├── department_hierarchy/
    │   └── departments_20260615.csv
    ├── product_catalog/
    │   └── products_20260618.json
    ├── value_streams/
    │   └── value_streams_202606.csv
    ├── cost_centers/
    │   └── cost_centers_20260615.csv
    ├── internal_orders/
    │   └── internal_orders_20260618.csv
    ├── exchange_rates/
    │   └── rates_20260618.json
    └── geography/
        └── geography_Q2_2026.csv
```

---

## 🔍 Sample Data Examples

### Employee Transactions (CSV)
```csv
TransactionID,EmployeeID,DepartmentID,Amount,Currency,TransactionType
1,10234,45,1250.50,USD,Expense
2,15678,102,3500.00,EUR,Purchase
```

### Budget Actuals (Parquet)
```
ActualID | FiscalYear | DepartmentID | Amount    | BudgetAmount | Variance
1        | 2025       | 45           | 125000.00 | 120000.00    | -5000.00
```

### Planning Submissions (JSON)
```json
{
  "submissionId": "uuid-here",
  "planVersionId": "PV1",
  "submissionDate": "2026-06-01T10:00:00",
  "planDetails": {
    "fiscalYear": 2026,
    "targetAmount": 500000.00,
    "currency": "USD"
  },
  "lineItems": [...]
}
```

---

## 🎛️ Customization

### Modify Data Volumes

Edit `generate_sample_data.py`:

```python
SIZE_PRESETS = {
    'custom': {
        'emp_trans': 50000,  # Your custom size
        'actuals': 75000,
        ...
    }
}
```

Then run:
```bash
python generate_sample_data.py  # Uses custom sizes
```

### Generate Single Source

Modify the script to comment out sources you don't need:

```python
# Comment out sources 6-15 if you only want first 5
# 6. Projects
# print("\n📊 6. PROJECT PORTFOLIO")
# ...
```

---

## ⚡ Performance Tips

### For Large Datasets

1. **Use Chunks**: Script automatically chunks large files
2. **Use SSD**: Store on SSD for faster I/O
3. **Increase RAM**: Large datasets benefit from 16GB+ RAM
4. **Use Parquet**: Parquet files are smaller and faster

### Parallel Generation

For even faster generation, run sources in parallel:

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as executor:
    executor.submit(generate_employee_transactions)
    executor.submit(generate_actuals_history)
    # etc.
```

---

## 🔧 Troubleshooting

### Error: Module not found

```bash
# Install missing packages
pip install pandas numpy faker pyarrow
```

### Error: Permission denied

```bash
# Check write permissions
chmod 755 data/bronze/

# Or run with sudo (not recommended)
sudo python generate_sample_data.py
```

### Error: Memory error

```bash
# Use smaller dataset
python generate_sample_data.py --small

# Or increase chunk size in script
CHUNK_SIZE = 50000  # Smaller chunks
```

### Files too large

```bash
# Use compression
import pandas as pd
df.to_csv('file.csv.gz', compression='gzip')

# Or use Parquet (automatically compressed)
df.to_parquet('file.parquet')
```

---

## 📊 Data Quality

### Validation

```python
import pandas as pd

# Check row counts
df = pd.read_csv('data/bronze/hr_employee/employees_20260618.csv')
print(f"Employee count: {len(df)}")

# Check for nulls
print(df.isnull().sum())

# Check data types
print(df.dtypes)
```

### Profiling

```python
# Generate data profile report
df.describe()
df.info()

# Check unique values
df['DepartmentID'].nunique()
```

---

## 🚀 Next Steps

After generating data:

1. **Explore Data**
   ```python
   import pandas as pd
   df = pd.read_csv('data/bronze/employee_transactions/emp_trans_20260618.csv')
   df.head()
   ```

2. **Load to SQL Server**
   ```python
   import pyodbc
   import pandas as pd
   
   conn = pyodbc.connect('your_connection_string')
   df.to_sql('EmployeeTransactions', conn, if_exists='append', index=False)
   ```

3. **Build Bronze → Silver Pipeline**
   - Cleanse data
   - Standardize formats
   - Deduplicate
   - Validate

4. **Create Gold Layer**
   - Star schema
   - Dimensional models
   - Aggregations

---

## 📝 Notes

- All data is **synthetic** (generated by Faker)
- Dates are realistic (last 2-5 years)
- IDs are consistent across sources (foreign keys work)
- Currencies: USD (70%), EUR (20%), GBP (10%)
- Data follows enterprise patterns and distributions

---

## 🆘 Support

**Issues?**
- Check `requirements.txt` is installed
- Verify Python 3.9+ is being used
- Check disk space (large datasets need GB)
- Review error messages carefully

**Questions?**
- See `docs/DATA_CATALOG.md` for schema details
- See `docs/GET_STARTED.md` for project setup
- Open GitHub issue for bugs

---

**🎉 Happy Data Generation!**

Generated with ❤️ by EFPF Platform  
Version: 1.0.0  
Last Updated: June 18, 2026
